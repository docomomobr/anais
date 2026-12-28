# _in — entrada a triar

Esta pasta é a caixa de entrada do projeto: qualquer arquivo novo que chegue sem lugar definido começa aqui, com o nome original.

Toda passagem pela pasta processa e esvazia o `_in/`: cada item é identificado, encaminhado à pasta canônica e aqui só permanece este `leiame.md`. O `_in/` nunca vira depósito.

Roteamento:

- editável (docx/odt/doc) ou PDF de artigo/seminário → `nacionais/<slug>/fontes/` ou `regionais/<grupo>/<slug>/fontes/` (nome original preservado); PDFs finais → `pdfs/`; descompactar zip antes; nunca versionar binário.
- documento técnico, relatório ou ata do projeto → `docs/` ou `docs/archive/` (histórico).
- backup do banco → `antigo/anais-db/` (fora do git).
- rascunho, download repetido ou temporário → `tmp/`.
- material sem destino conhecido → decidir o destino na triagem; não deixar em `_in/`.
