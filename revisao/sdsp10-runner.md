# sdsp10 — Runner de revisão

Pipeline: revisao | Gerado: 2026-12-28 | Artigos: 56
Referência: [pipeline_revisao.md](../docs/pipeline_revisao.md)

## Cobertura inicial

| Campo | N/56 | % |
|-------|-------|---|
| abstract | 56 | 100% |
| abstract_en | 56 | 100% |
| keywords | 56 | 100% |
| keywords_en | 56 | 100% |
| references | 56 | 100% |
| title_en | 56 | 100% |
| sections | 4 | — |

---

## Fase 0 — Diagnóstico e preenchimento

- [ ] **0.0** Checkpoint: `sqlite3 anais.db .dump > anais.sql` + commit
- [ ] **0.1** Levantar padrão de metadados (query cobertura → classificar campos)
- [ ] **0.2** Listar artigos fora do padrão (campos esperados mas ausentes)
- [ ] **0.3** Reinspecionar PDFs dos artigos fora do padrão (hierarquia: docx → plumber → pdftotext)
- [ ] **0.3b** Extrair fontes plumber
  ```
  python3 scripts/extrair_fontes_plumber.py --slug sdsp10 --profile-only
  python3 scripts/extrair_fontes_plumber.py --slug sdsp10
  ```
- [ ] **0.4** Seções/sessões — verificar nesta ordem:
  1. `fontes/` do seminário (HTML/XML de DVDs, sumários, programas)
  2. Folha de rosto dos artigos (cabeçalho do PDF indica eixo/sessão)
  3. Site original (campo `source` na tabela `seminars`)
  4. Busca na internet / Wayback Machine
  5. Site PROPAR (apenas Sul): `https://www.ufrgs.br/propar/wp-content/uploads/`
- [ ] **0.5** Preencher lacunas no banco (salvar JSON antes, verificar idioma dos abstracts)
- [ ] **0.6** Extrair metadados EN: `python3 scripts/extrair_metadados_en.py --slug sdsp10`
- [ ] **0.7** Extrair metadados ES (title_es, subtitle_es, abstract_es, keywords_es do plumber — independe do locale)
- [ ] **0.8** Verificar abstracts + auto-fix
  ```
  python3 scripts/validate_metadata.py --slug sdsp10 --fix
  ```
  Depois: varredura manual (truncamento, lixo, cruzamento de idiomas)

## Fase 1 — Revisão automática

- [ ] **1.1a** Títulos PT: seed + normalizar + revisão LLM
  ```
  python3 dict/seed_authors.py && python3 dict/seed_titles.py --apply
  python3 scripts/normalizar_maiusculas.py --slug sdsp10 --dry-run
  python3 scripts/normalizar_maiusculas.py --slug sdsp10
  ```
  → Revisão LLM palavra por palavra (ver §1.1a)
- [ ] **1.1b** Títulos EN/ES:
  ```
  python3 scripts/normalizar_titulos_en.py --slug sdsp10 --dry-run
  python3 scripts/normalizar_titulos_en.py --slug sdsp10
  ```
- [ ] **1.1c** Revisão LLM títulos EN/ES (cada título vs PDF)
- [ ] **1.2a** Refs limpeza base
  ```
  python3 scripts/clean_references.py --slug sdsp10 --dry-run
  python3 scripts/clean_references.py --slug sdsp10
  python3 scripts/check_references.py --slug sdsp10 --summary
  ```
- [ ] **1.2b** Refs sweep (8 passadas)
  ```
  python3 scripts/fix_validation_issues.py --slug sdsp10 --sweep-refs --dry-run
  python3 scripts/fix_validation_issues.py --slug sdsp10 --sweep-refs
  ```
- [ ] **1.2b+** Re-backfills: `python3 scripts/clean_references.py --slug sdsp10`
- [ ] **1.2c** Refs revisão LLM — TODOS os artigos vs fontes (ver §1.2c)
- [ ] **1.3** Keywords
  ```
  python3 scripts/fix_validation_issues.py --slug sdsp10 --clean-keywords --dry-run
  python3 scripts/fix_validation_issues.py --slug sdsp10 --clean-keywords
  ```
- [ ] **1.5** Loop validação: `python3 scripts/fix_validation_issues.py --slug sdsp10 --loop`
- [ ] **1.6** Cobertura de metadados + metadados do seminário (título, ISBN, editora)
- [ ] **1.7** Autores: verificar completude vs PDF (confrontar cada artigo com o PDF)
- [ ] **1.8** Dedup autores: `python3 dict/seed_authors.py && python3 scripts/dedup_authors.py`
- [ ] **1.9** ORCID: `python3 scripts/fetch_orcid.py --search --slug sdsp10` → `--review` → `--apply`
- [ ] **1.10** Revisão LLM final — TODOS os artigos, TODOS os campos vs plumber
  Para CADA artigo: ler o plumber INTEIRO, confrontar CADA campo (título, subtítulo,
  abstract, abstract_en, keywords, keywords_en, title_en, refs) com o texto do PDF.
  Corrigir na hora (R8). Registrar resultado de CADA artigo abaixo.
  **ATENÇÃO**: subtítulo começa com minúscula (exceto nome próprio/sigla/expressão consolidada).
  PDFs em ALL CAPS devem ser convertidos respeitando essa regra.
  Ver §1.10 do pipeline para procedimento detalhado.
  **1.10 — Resultado por artigo:**
  - [ ] sdsp10-001:
  - [ ] sdsp10-002:
  - [ ] sdsp10-003:
  - [ ] sdsp10-004:
  - [ ] sdsp10-005:
  - [ ] sdsp10-006:
  - [ ] sdsp10-007:
  - [ ] sdsp10-008:
  - [ ] sdsp10-009:
  - [ ] sdsp10-010:
  - [ ] sdsp10-011:
  - [ ] sdsp10-012:
  - [ ] sdsp10-013:
  - [ ] sdsp10-014:
  - [ ] sdsp10-015:
  - [ ] sdsp10-016:
  - [ ] sdsp10-017:
  - [ ] sdsp10-018:
  - [ ] sdsp10-019:
  - [ ] sdsp10-020:
  - [ ] sdsp10-021:
  - [ ] sdsp10-022:
  - [ ] sdsp10-023:
  - [ ] sdsp10-024:
  - [ ] sdsp10-025:
  - [ ] sdsp10-026:
  - [ ] sdsp10-027:
  - [ ] sdsp10-028:
  - [ ] sdsp10-029:
  - [ ] sdsp10-030:
  - [ ] sdsp10-031:
  - [ ] sdsp10-032:
  - [ ] sdsp10-033:
  - [ ] sdsp10-034:
  - [ ] sdsp10-035:
  - [ ] sdsp10-036:
  - [ ] sdsp10-037:
  - [ ] sdsp10-038:
  - [ ] sdsp10-039:
  - [ ] sdsp10-040:
  - [ ] sdsp10-041:
  - [ ] sdsp10-042:
  - [ ] sdsp10-043:
  - [ ] sdsp10-044:
  - [ ] sdsp10-045:
  - [ ] sdsp10-046:
  - [ ] sdsp10-047:
  - [ ] sdsp10-048:
  - [ ] sdsp10-049:
  - [ ] sdsp10-050:
  - [ ] sdsp10-051:
  - [ ] sdsp10-052:
  - [ ] sdsp10-053:
  - [ ] sdsp10-054:
  - [ ] sdsp10-055:
  - [ ] sdsp10-056:

## Fase 2 — HTML de revisão + checkpoint

- [ ] **2.0** Validação final + HTML + commit
  ```
  python3 scripts/validate_metadata.py --slug sdsp10 --fix
  python3 scripts/gerar_revisao_html.py sdsp10
  sqlite3 anais.db .dump > anais.sql
  git add anais.sql revisao/sdsp10-* && git commit -m "sdsp10 revisão automática (Fases 0-2)"
  ```

→ Próximo: [pipeline de revisão humana](../docs/pipeline_revisao_humana.md)

## Fase 3 — Aprendizado (após revisão humana)

- [ ] **3.1** Diagnóstico unificado (correções automáticas + humanas → causa raiz)
- [ ] **3.2** Atualizar dict.db (remover genéricos, adicionar nomes próprios)
- [ ] **3.3** Atualizar scripts (se >=3 artigos com mesmo erro não coberto)
- [ ] **3.4** Atualizar pipeline (se gaps na ordem de execução)
- [ ] **3.5** Verificar: dry-run sem regressão
- [ ] **3.6** Registrar aprendizado (JSON + MEMORY.md)
- [ ] **3.7** Revisão de engenharia (autoavaliação + lints)
- [ ] **3.8** Checklist de conclusão
- [ ] **3.9** Fechar: dump + commit + push + CLAUDE.md
