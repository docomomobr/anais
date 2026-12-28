# todo — anais (Docomomo Brasil)

Acervo e indexação do site no Google. Regras em AGENTS.md; estado em handoff.md; histórico em docs/devlog.md.

## acervo

- [ ] incorporar os anais do sdrj05
- [ ] incorporar os anais do sdsp10 — **10º Seminário Docomomo São Paulo** (IAB-SP, 12–15/08/2026), tema "Patrimônio moderno: tensões, permanências e desafios éticos de sua preservação". Página do seminário: https://www.nucleodocomomosp.com.br/10º-seminário-sp ; trabalhos aprovados: https://nucleodocomomosp.wixsite.com/10docomomosp/cópia-programação ; Caderno de resumos: https://www.nucleodocomomosp.com.br/_files/ugd/e5628e_7042f54b4e4d44aca09c791fd5595d72.pdf ; Anais (Google Drive): https://drive.google.com/file/d/1wpRz62i4AmphpG6KQthlIoTtdlcUzoD7/view . São **57 trabalhos** aprovados distintos (31 para apresentação e publicação + 26 para publicação, conferido na página de trabalhos aprovados; 57 títulos únicos). Os editáveis chegaram pelo `_in/` em 28/12/2026 e foram triados para `regionais/se/sdsp10/fontes/` (75 arquivos: 66 docx, 8 pdf, 1 jpeg; 141 MB). Pipeline de incorporação e validação automática executados em 28/12/2026: 56 artigos no banco (YAML, PDFs divididos, plumber, normalização, título EN, limpeza de refs/keywords, dump). Restam 25 alertas de validação (A11 21, A10 2, A14 1 falso positivo, A19 1 da fonte) para a revisão LLM/humana; falta publicação. Pendências: duplicata dos “Álbuns” (escolhida 880-898) e “Atualização energética” ausente do volume (ver `revisao/sdsp10-rev-status.md`).

## diagnóstico de 2026-12-15 (após o deploy dos patches 1–3)

Defeitos técnicos resolvidos; efeito na indexação ainda desconhecido. Os últimos números do GSC são de 10/12 (22 páginas indexadas), anteriores ao deploy das 2h26.

- Conferido no build do código publicado (`9f23da9a3`): 0 links internos quebrados, 0 listas de palavras-chave trocadas, 5.862 URLs no sitemap, 7.595 páginas de palavra-chave com `noindex`. Conferido no ar por amostra: home, `sdbr15-009`, `/keywords/modern-heritage/`, sitemap.
- Home: o Google a escolheu como canônica e mesmo assim a recusou (rastreada em 07/12, antes do texto novo). Descarta a hipótese do 301 para a home.
- Nacionais (sdbr01–15): parecem indexados sob o endereço antigo de `publicacoes`. Base: só 3 títulos buscados; falta confirmar.
- Regionais e sdbr16 (1.663 artigos): conhecidos pelo Google, mas quase sem rastreamento. É o problema real. Causa mais provável: baixa autoridade (3 links externos no GSC, todos de `docomomobrasil.com`).
- Zenodo: perde força como causa principal; nos 3 títulos sem URL antiga buscados, ele também não aparece.
- Defeito que continua: todo push muda o `lastmod` de todas as páginas do sitemap, até commit só de devlog, porque o CI baixa o repositório sem histórico. O Google só usa a data se ela for exata.

## indexação: fila aberta

- [ ] ler os 37 textos do patch 4 (`revisao/sdnne10-texto-integral/`); o sdnne10 é regional, o grupo com problema
- [ ] conseguir links externos para os anais (universidades, ANPARQ, IAB, Wikipédia)
- [ ] domínio antigo `docomomo.org.br`: concentra 168 links de 89 artigos da Wikipédia (pt, en, es), quase todos para PDFs dos anais nacionais (`/seminario%205%20pdfs/...`, 3º e 5º a 10º seminários); o Wayback guarda 604 desses PDFs com endereço. O domínio saiu do controle da entidade (registrado por terceiro em 18/11/2023; expirado em 18/11/2026; `inactive` no registro.br em 20/12). Dois caminhos, que se somam: (a) se a associação reaver o domínio, montar o mapa PDF antigo → página do artigo (301) a partir do CDX do Wayback e do `anais.db`; (b) independentemente disso — e é a solução durável (decisão do Danilo, 20/12) — corrigir na Wikipédia os links para os PDFs antigos. Os dois caminhos usam o mesmo mapa "PDF antigo → artigo nos anais → DOI", que se monta uma vez. Regras conferidas na pt.wikipedia em 20/12: conta pessoal do Danilo (a política de nomes proíbe conta com nome de organização); conflito de interesses declarado na página de usuário; proposta da troca em lote numa discussão (WikiProjeto Arquitetura ou Esplanada), com a lista e a explicação do domínio usurpado, porque edições de quem tem conflito são "fortemente desencorajadas" e as permitidas incluem "remover spam" e "edições aprovadas na página de discussão"; depois, edição em lotes pequenos, com resumo explícito ("docomomo.org.br não pertence ao Docomomo Brasil desde 2023; texto em anais.docomomobrasil.com, DOI …"). Em cada citação: `url` → página do artigo nos anais, **sem `doi=` do Zenodo** (não usar o DOI, para não mandar o leitor ao Zenodo); se não houver correspondente, `arquivourl` do Wayback com `urlmorta=usurped` (valor aceito pelo módulo de citação). Na en.wikipedia (7 links), usar pedido de edição com {{edit COI}}. A consulta ao registro.br e a decisão de pedir o domínio estão na frente do site (`../site/revisao/avaliacao-site-docomomobrasil-261220.md`, seção 6, item 1). **Proposta publicada em 20/12/2026 em [[Wikipédia:Esplanada/propostas]]** ("Substituição de links quebrados de docomomo.org.br (20dez2026)"), com a lista em [[Usuário:Daniloarq/Lista links docomomo]]. As 73 páginas em pt foram editadas em 20/12 (78 URLs) e as 3 em en (4 URLs; log em `revisao/wikipedia-links-261220/`); em es, os 11 pedidos de edição foram feitos nas páginas de discussão em 20/12 (log em `revisao/wikipedia-links-261220/`); falta a edição dos artigos após resposta. As 11 páginas em es são o que resta. Acompanhar a discussão e eventual reversão.
- [ ] verificar `publicacoes.docomomobrasil.com` no GSC (tag na página inicial do domínio antigo), para confirmar o caso dos nacionais
- [ ] ligar "Enforce HTTPS" em Settings → Pages, com conta administradora
- [ ] rever a relação Zenodo → anais: os registros de artigo declaram `isIdenticalTo` a página do artigo nos anais (conferido em 20/12 no 19294722, sdnne09-001; também `isPartOf` a edição). "Idêntico" pode levar o Google a tratar os dois como cópia e escolher o Zenodo. Decidir se troca a relação (ex.: `isVersionOf`/`isSupplementTo`) em todos os registros via `scripts/fix_zenodo_metadata.py`, de preferência depois da medição de 14/01 para não misturar efeitos. Origem: `../site/revisao/avaliacao-site-docomomobrasil-261220.md`, seção 9.1
- [ ] 2027-01-14 medir no GSC: home, regionais e total de indexadas; decidir então o `noindex` das páginas de autor (começar pelos 1.885 autores com um só artigo)
- [ ] 2027-02-13 segunda medição

## pendência para o próximo seminário

- [ ] ao acrescentar novo seminário, rodar `python3 scripts/numeros_acervo.py --write` (atualiza `.zenodo.json` e `README.md`; hoje defasados desde a entrada de `sdbr10-119`, em 20/12/2026: 3.105 artigos, 1.779 nacionais) e fazer a release do dataset (`docs/zenodo_dataset.md`). Home e `/editorial` já se atualizam sozinhas no build.
