# todo — anais (Docomomo Brasil)

Acervo e indexação do site no Google. Regras em AGENTS.md; estado em handoff.md; histórico em docs/devlog.md.

## acervo

- [ ] incorporar os anais do sdrj05
- [ ] incorporar os anais do sdsp10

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
- [ ] verificar `publicacoes.docomomobrasil.com` no GSC (tag na página inicial do domínio antigo), para confirmar o caso dos nacionais
- [ ] ligar "Enforce HTTPS" em Settings → Pages, com conta administradora
- [ ] rever a relação Zenodo → anais: os registros de artigo declaram `isIdenticalTo` a página do artigo nos anais (conferido em 20/12 no 19294722, sdnne09-001; também `isPartOf` a edição). "Idêntico" pode levar o Google a tratar os dois como cópia e escolher o Zenodo. Decidir se troca a relação (ex.: `isVersionOf`/`isSupplementTo`) em todos os registros via `scripts/fix_zenodo_metadata.py`, de preferência depois da medição de 14/01 para não misturar efeitos. Origem: `../site/revisao/avaliacao-site-docomomobrasil-261220.md`, seção 9.1
- [ ] 2027-01-14 medir no GSC: home, regionais e total de indexadas; decidir então o `noindex` das páginas de autor (começar pelos 1.885 autores com um só artigo)
- [ ] 2027-02-13 segunda medição
