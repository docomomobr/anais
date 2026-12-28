# sdsp10 — 10º Seminário Docomomo São Paulo (2026)

## Diagnóstico — sdsp10 (56 artigos)

- Fonte primária: 56 docx em `regionais/se/sdsp10/fontes/artigos/` (extração via `regionais/se/scripts/construir_sdsp10.py`, que usa `extract_metadata` de `scripts/extrair_metadados_doc.py`).
- PDFs: `regionais/se/sdsp10/pdfs/sdsp10-001.pdf` … `sdsp10-056.pdf`, divididos do PDF completo `sdsp10_anais.pdf` (945 pp., Google Drive do seminário); `split_pdf.py` com fallback pypdf (sem qpdf na máquina).
- Contraprova: `fontes_plumber/` gerado para 100% dos artigos (56 jsonl + `sdsp10_anais.jsonl`).
- Mapeamento: `regionais/se/sdsp10/mapeamento-fontes.tsv` (77 linhas, inclui não-artigos e pendências).

### Padrão de metadados

- abstract — 100% (56/56)
- abstract_en — 100% (56/56)
- abstract_es — 100% (56/56)
- keywords — 100% (56/56)
- keywords_en — 100% (56/56)
- keywords_es — 100% (56/56)
- references — 100% (56/56)
- title_en — 56/56 (103 alertas A34: caixa alta vinda do docx; normalização EN/ES ainda não feita)
- title_es — 52/56 (4 sem tradução ES no docx)

### Progresso

- ✅ 0.0 — Checkpoint inicial: backup `antigo/anais-db/anais.db.backup_pre_sdsp10_261228`; `anais.sql` atualizado
- ✅ Fase 1 — Aquisição/organização: 56 artigos em `fontes/artigos/`; 18 não-artigos + duplicata em `fontes/nao-artigos/`; PDF completo copiado e dividido em 56 PDFs (0 erros; contagem de páginas conferida)
- ✅ Fase 2 — Extração: docx (título/subtítulo PT-EN-ES, autores, afiliação, e-mail, resumo/abstract/resumen, keywords, refs) + plumber 100% (57 arquivos, 12.409 blocos)
- ✅ Fase 3 — YAML/mapeamento: `regionais/se/sdsp10.yaml` (56 artigos) e `mapeamento-fontes.tsv`
- ✅ Fase 7.1 — Importação incremental `--incremental --only sdsp10`: 56 artigos, 106 vínculos de autor; 4 seções (eixos); autores/ORCIDs/variantes preservados
- ✅ 7.1b/7.2 — `seed_authors.py` (43 nomes novos), `seed_titles.py --apply` (41), `normalizar_maiusculas.py --slug sdsp10` (56/56 alterados), `dict/dump_db.py`
- ✅ 1.1b — `normalizar_titulos_en.py --slug sdsp10`: 56/56 títulos EN normalizados (A34 resolvido)
- ✅ 1.2a/1.2b/1.2b+ — `clean_references.py`, `fix_validation_issues.py --sweep-refs` (42 artigos alterados; 39 lixo, 29 refs split, 6 não-refs removidas, 1 fragmento juntado, 1 duplicata), re-`clean_references.py`
- ✅ 1.3 — keywords limpas na geração (`construir_sdsp10.py` separa por ponto/vírgula); `fix_validation_issues --clean-keywords` não é mais necessário
- ✅ 1.5 — `validate_metadata.py --slug sdsp10`: 25 alertas remanescentes (abaixo)
- ✅ 7.3 — `check_quality.py --fix` (2 corrigidos), `fix_validation_issues.py --loop` (sem correções adicionais)
- ✅ 7.7/7.8 — `export_db_to_yaml.py --slug sdsp10`; `dump_anais_db.py` (`anais.sql`); `gerar_runner.py sdsp10`
- ✅ Fase 1–2 — revisão automática e HTML de revisão (`revisao/revisao-sdsp10.html`); 5 alertas restantes são fonte/falso positivo
- ⏳ Revisão humana — PENDENTE
- ⏳ Publicação (`SEMINARS`, `numeros_acervo.py --write`, release dataset) — PENDENTE

### Validação final (5 alertas em 4 artigos — revisão LLM feita)

- A10 backfill pendente — 2 (sdsp10-020, `_____` nas duas primeiras refs; fonte traz assim)
- A11 ref longa (concat?) — 1 (sdsp10-017: referência de congresso longa, legítima)
- A14 abstract contaminado — 1 (sdsp10-029: falso positivo — “ao máximo de componentes”)
- A19 abstract truncado? — 1 (sdsp10-042: o docx/fonte termina em “Brasilia”, sem ponto)
- A12, A28 e A34: 0; revisão dos 5 alertas restantes considerou todos fonte/falso positivo.

### Pendências de decisão/registro

- **Duplicata**: `429-446.docx` (Eixo 2) e `880-898.docx` (Eixo 4) são duas versões do artigo de Clara T. Homem de Melo sobre os álbuns Sugestões; escolhida a versão 880–898; 429–446 preservada em `fontes/nao-artigos/duplicado/` e marcada como excluída no mapeamento. Aguardando confirmação dos organizadores.
- **Faltante no volume**: “Atualização energética e conservação da arquitetura moderna — notas sobre a integração fotovoltaica” consta da lista de aprovados do site, mas não existe no PDF publicado nem nos docx; registrado no mapeamento como aprovado ausente.
