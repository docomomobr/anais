# Mapeamento links da Wikipédia (docomomo.org.br) → artigos atuais dos anais

Concluído em 19–20/12/2026. Fontes: API `exturlusage` da Wikipédia (pt, en, es; namespace 0);
`revisao/site_antigo/*_trabalhos.htm` (URL antiga → título); `nacionais/docs/wp_artigos/*_wp.txt`
(PDF → título/seminário); `anais.db` (títulos atuais).

Resultado do mapeamento: **96 de 100 pares** página–URL mapeados para **69 artigos distintos**,
em **87 páginas** da Wikipédia — 73 em pt (78 links), 11 em es (14 links) e 3 em en (4 links).
4 pares não são artigos: página inicial (`/`), `portaretratos Baltar.htm`,
`porta-retratos/portaretratos Bolonha.htm`, `MAPA Roteiro Cataguases.pdf`.

Arquivos:
- `mapeamento.tsv` — os 96 pares mapeados (lang, página, URL antiga, id do artigo, título, URL nova, DOI, modo).
- `sem-mapear.tsv` — os 4 pares não-artigo.
- `por-pagina.tsv` — consolidado por página (URLs antigas, novas e DOIs).
- `wiki-links-originais.csv` — os 100 pares extraídos da Wikipédia.
- `edicoes-pt-261220.tsv` e `log-edicoes-pt-261220.txt` — as 73 páginas em português editadas em
  20/12/2026, com o id da revisão de cada uma (78 links substituídos).
- `proposta-wikitext.txt`, `proposta-discussao.md`, `pagina-usuario-wikitext.txt` — texto da proposta
  publicada em [[Wikipédia:Esplanada/propostas/Substituição de links quebrados de docomomo.org.br (20dez2026)]]
  e da declaração de conflito de interesses em [[Usuário:Daniloarq]]; a lista publicada em
  [[Usuário:Daniloarq/Lista links docomomo]] está em `lista-pt-wikitext.txt`.
- `lista-es-wikitext.txt` e `lista-en-wikitext.txt` — listas para as wikis em espanhol e inglês
  (ainda não editadas; tratar via pedido de edição nas páginas de discussão).

Resolvidos por tema/autor/edição:
- `seminario2016.docomomo.org.br/artigos_publicacao/DOCO_PE_MELO_91.pdf` → `sdbr11-081` (Maria Cicília de Oliveira Melo, 11º Seminário, 2016).
- `seminario2016.docomomo.org.br/artigos_publicacao/DOCO_PE_MANENTI.pdf` → `sdbr11-078` (Leandro Manenti, 11º Seminário, 2016).
- `wp-content/uploads/2018/04/O-Moderno-no-Rio-do-Risco-ao-Risco.pdf#page=235` → `sdrj04-015` (Paulo Jardim, 4º Seminário Rio, 2017, p. 235-256).
- `seminario 10 pdfs/ST_07.pdf` → `sdbr10-119` ("Entre paradigmas: Instituto Central de Ciências da UnB", Christine Ramos Mahler, X Seminário, 2013). O PDF foi recuperado do Wayback e incorporado ao acervo em 20/12/2026.

Estado em 20/12/2026: **pt feito** (73 páginas editadas; ver `edicoes-pt-261220.tsv`; mais `Edifício Jorge Machado Moreira`, que usava link do Wayback para o PDF antigo, também corrigido) e **en feito** (3 páginas, 4 links; ver `log-edicoes-es-en-261220.txt`); **es: pedidos de edição feitos nas 11 páginas de discussão** em 20/12 (`Discusión:…`, predefinição `{{Solicitud de edición}}`, sem DOI do Zenodo; ver `log-pedidos-es-261220.txt`); a edição dos artigos aguarda resposta nas discussões (a conta não está autoconfirmada em es.wikipedia).
Proposta na Esplanada publicada em 20/12/2026, aguardando discussão.
