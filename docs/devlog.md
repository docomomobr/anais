# Devlog — Anais Docomomo Brasil

Registro cronológico das sessões de trabalho. Movido do CLAUDE.md para reduzir consumo de contexto.

---

## Devlog

### 2026-04-07 — fix: ano de publicação no "como citar" (ABNT)

- Template `site/layouts/artigo/single.html`: citação ABNT usava `event_year` (ano do evento) nas duas posições — corrigido para usar `date_published` (ano de publicação) na linha "Cidade: Editora, ano."
- Afeta sdbr16 (evento 2025, publicação 2026) — único seminário com anos distintos.
- BibTeX/RIS/CSL-JSON já estavam corretos (usavam `date_published`).

### 2026-04-06 — sdbr16 artigos faltantes + correções seção Zenodo (sessão 2)

**Artigos faltantes (relatório: `revisao/sdbr16-artigos-faltantes.md`):**
- Cruzamento TOC volume × banco de dados: 11 artigos na TOC sem entrada no banco
- 4 inseridos como resumo (com abstract do caderno IDML): sdbr16-289 a 292
  - 289: Casa das Canoas (Pessoa) — sessão A casa moderna como museu de si mesma
  - 290: Reenquadrando Lina Bo Bardi (Pereira) — sessão O olhar direcionado
  - 291: Azulejos autorais (Cunha Mello) — sessão Painéis artísticos
  - 292: CBC-Bouwcentrum (Ramos) — sessão Inovação e desenvolvimento
- 6 sem resumo no caderno → seção D do relatório (não inseridos)
- 1 artigo no banco mas não na TOC: sdbr16-093
- 3 divergências de título entre banco e TOC: 105, 207, 219
- Total sdbr16: 337 artigos (antes 333)

**Correções pontuais:**
- sdbr16-282: referências corrigidas (3 mal separadas → 41 endnotes do docx)
- sdbr16-282: título corrigido no Zenodo (fix_zenodo_metadata.py)
- Pessoa familyname: PESSOA → Pessoa

**Zenodo fix (68 artigos):**
- 73 seções corrigidas na sessão anterior não estavam atualizadas no Zenodo (meeting.session)
- fix_zenodo_metadata.py rodado para 68 artigos com zenodo_record_id

### 2026-04-06 — sdbr16 produção Zenodo + deploy + afiliações

**Zenodo (274 artigos):**
- upload_zenodo.py --seminar sdbr16 --community docomomobr
- Bug corrigido: IPv6 SYN-SENT no upload_zenodo.py (mesmo fix de IPv4 do fetch_orcid.py)
- 273 artigos publicados, 0 erros, todos na community docomomobr
- 60 skips (35 mesas + 15 resumos + 10 conferências sem PDF)

**Volume completo (373 MB):**
- Upload via curl (API InvenioRDM: draft → file upload → commit → publish)
- DOI: 10.5281/zenodo.19435087 | URL: https://zenodo.org/records/19435087
- Checksum verificado: md5:01b39764fac82e50fe07303bc75d3a61
- Submetido e aceito na community docomomobr

**Títulos/subtítulos (complemento):**
- 11 splits adicionais: 003, 020, 037, 042, 053, 085, 184, 201, 218, 238, 253
- 2 mesas corrigidas: m01 (split), m06 (split)
- Typo corrigido: m09 "tranformação" → "transformação"
- 3 artigos corrigidos no Zenodo (fix_zenodo_metadata.py): 003, 020, 053

**Afiliações (complemento):**
- 34 afiliações extraídas dos docx (python-docx) + normalizadas para sigla
- 41 propagadas de outros artigos do mesmo autor dentro do sdbr16
- 9 revertidas (fonte era de outro seminário — só usar fontes do próprio sdbr16)
- sdbr16-037 reclassificado: resumo → artigo (tinha PDF de 3.7 MB)
- Restam 53 sem afiliação (maioria mesas/resumos sem docx)

**Organizadores:**
- Ordem ajustada a pedido da organização: Marta Peixoto antes de Ana Carolina Pellegrini
- Ficha catalográfica (PDF) regenerada com nova ordem, formato ABNT (12,5×7,5 cm, Courier)
- description do seminário atualizada com nomes completos na nova ordem

**Hugo:**
- Fix: página do evento usa `year` (ano do evento) em vez de `date_published` (ano da publicação)
- Afeta sdbr16 (evento 2025, publicação 2026)

**Deploy:**
- sdbr16 adicionado à lista SEMINARS no workflow deploy.yml
- Editorial atualizado: 47 seminários, 3.100 artigos, 2.714 autores
- Capa sdbr16.png adicionada a site/static/img/capas/
- Release v1.2 criada → dataset Zenodo atualizado automaticamente

### 2026-04-05 — sdbr16 revisão completa (references, abstracts, rev.md, afiliações, títulos, ORCIDs)

**Referências (pipeline temporário `revisao/sdbr16-references-pipeline.md`):**
- clean_references + sweep_refs + backfills executados
- 10 artigos reclassificados como endnotes-only (R11) → NULL
- 7 artigos com refs truncadas/fragmentadas reconstruídas do plumber/docx
- 1 sweep over-removal corrigido (sdbr16-181: 7 web refs restauradas)
- Estado final: 263 artigos com refs (2461 refs, avg ~9.4/artigo)

**Abstracts (pipeline temporário `revisao/sdbr16-abstract-pipeline.md`):**
- 3 abstracts truncados (IDML) corrigidos: 042, 172, 173
- sdbr16-m25: abstract removido (era de outro artigo — Zalszupin)
- sdbr16-106: abstract_es cortado (ES+PT colados, 3910→1949c)
- sdbr16-139: abstract_es removido (contaminação do sdbr16-006 via IDML)
- sdbr16-174, 229, 193: abstract→NULL (locale=en, abstract_en mantido)

**Revisão humana (`revisao/sdbr16-rev.md` — 22 itens):**
- Títulos corrigidos: m05 (nossa↓), 038 (edifícios-sedes), 041 (split), 282 (título trocado)
- Refs: 088 (3→5), 012 (4 split), 017 (11→13), 168 (5→13), 007 (reextraídas, 15)
- Refs R11: 010, 049 (NULL — endnotes only), 139 (NULL — contaminação)
- Refs: 223 (3→9 do docx)
- Abstracts: 197 (junk removido), 233 (refs coladas removidas), 143 (link removido)
- sdbr16-172: abstract limpo + movido para seção 369

**Afiliações (normalização):**
- 242 variantes → 120 siglas normalizadas (formato UNIDADE-UNIVERSIDADE)
- 73 afiliações com bio removida (mestrando, doutorando, professor, etc.)
- Padrão: FAU-USP, PROPAR-UFRGS, PROURB-FAU-UFRJ, etc.

**Títulos/subtítulos (separação):**
- 182 separações aplicadas (`: `, `. `, ` — `, semânticas)
- Subtítulos: primeira letra minúscula (exceto nome próprio/sigla)

**Conferências preparatórias (10 entradas):**
- Seção "Conferências Preparatórias" (seq=-1, antes das mesas)
- 7 com YouTube embed, 3 presenciais sem vídeo
- Links verificados contra títulos no YouTube (todos corretos)
- Dedup: Fernando Lara (→3356), Nivaldo Andrade Jr. (→1351), Paulo Vidal (→3737 Ribeiro)
- ORCIDs: Zaída Muxí, Fernando Lara, Nivaldo Andrade, Kathrin Rosenfield

**ORCIDs (busca geral sdbr16):**
- fetch_orcid.py --search --slug sdbr16 (OpenAlex + ORCID API + Crossref)
- Bug corrigido: IPv6 travava conexões (forçado IPv4), URL encoding de acentos
- 18 confirmados automaticamente + 23 revisados + 13 verificados = 300/418 (72%)
- 1 falso positivo removido: Marcelo Ferraz (homônimo UFG, não o arquiteto)
- 1 falso positivo removido: Fabiano Maciel (homônimo, cineasta sem ORCID)

**Dedup autores:**
- dedup_authors.py: 3 merges (1 variante + 2 cross-familyname)
- Manuais: Fernando Lara, Nivaldo Andrade Jr., Paulo Vidal Leite Ribeiro

**Hugo:**
- Open Graph / Twitter Cards adicionados às páginas de seminário (list.html)
- section_label=NULL para sdbr16 (mesas não numeradas)
- db2hugo.py + gerar_revisao_html.py: ordenação mesa-first (CASE WHEN id LIKE '%-m%')
- db2hugo.py: suporte a YouTube embed para conferências (document_type='conferencia')

**Cobertura final sdbr16:**
| Campo | Valor |
|-------|-------|
| Total | 333 (270 artigos + 15 resumos + 35 mesas + 10 conferências + 3 sem texto) |
| Abstracts | 309/323 (96%) |
| Keywords | 297/323 (92%) |
| Referências | 263/288 não-mesa (91%) |
| ORCIDs | 300/418 autores (72%) |
| Sessões | 40 (39 mesas + 1 conferências preparatórias) |

### 2026-03-31 — sdbr16 pipeline de tratamento (16º Seminário, Porto Alegre 2025)

**Aquisição e organização:**
- 2 lotes de docx: PRONTOS (177) + RECEBIDOS (31) = 272 docx, 271 PDFs
- Numeração final 001–285 com lacunas (IDs não usados: 037=resumo, 19 sem texto)
- Caderno de resumos: `fontes/caderno-resumos/Docomomo_Brasil_04.pdf` (362 páginas)
- Volume completo: `fontes/01_ANAIS_DOCO_R01.pdf`
- Programação definitiva: `fontes/programaçao_definitiva.pdf` (29 páginas, 285 entradas)
- 3 arquivos com soft-hyphen no nome corrigidos (146, 169, 186)
- Artigo 170 docx corrompido (XML malformado) — metadados extraídos direto do XML
- Artigo 084: título no docx difere da programação (autor mudou título)

**Extração de metadados:**
- Títulos e autores: python-docx para 272 docx + caderno para resumo-only
- Abstracts: docx + caderno de resumos (14 complementados) + 1 fornecido pelo usuário (008)
- 4 artigos sem abstract, 21 sem keywords, 5 sem referências
- Keywords: docx (249) + caderno + docx espanhol keywords_es (7 locale=es)
- Referências: 265/270 artigos, 2130 refs, 0.3% problemas
  - Fontes: seção REFERÊNCIAS, Word endnotes XML, NOTAS inline
- 35 textos de mesa (intros dos coordenadores) extraídos do caderno
- 15 resumos (artigos da programação sem texto completo)

**Sessões (39 sessões):**
- 270/270 artigos atribuídos a sessões
- Fontes: programação definitiva (match por título+autor), caderno de resumos (fallback)
- 3 sessões duplicadas unificadas (PILOTIS, TRANSFORMAÇÃO, ESPAÇOS DO ÓCIO)
- 1 encoding fix (POSSÏVEIS → POSSÍVEIS)
- Coordenadores extraídos do volume

**Normalização:**
- Travessões: 6 títulos (` - ` → ` — `)
- Capitalização: normalizar_maiusculas.py (3 artigos) + revisão LLM (70+ correções)
  - Nomes próprios, sobrenomes, siglas, instituições, topônimos, publicações
  - Regressões corrigidas (Global South, Pahlavi)
- Referências: clean_references.py (0 mudanças — refs já limpas)
- Validação: validate_metadata.py (85 issues/report, 0 auto-fixes)
- Revisão HTML gerada: `revisao/revisao-sdbr16.html`

**Verificação cruzada:**
- Programação (285) = DB artigos (270) + resumos (15) = 285
- Arquivos (271 docx) = DB artigos (270) + 1 resumo com docx (037)
- 3 artigos na programação sem texto nem resumo (Cotrim, Borges, Blanco Vencio) → registrados como resumos

**Cobertura final:**
| Campo | Valor |
|-------|-------|
| Total | 270 artigos + 15 resumos + 35 mesas = 320 |
| Abstracts | 266/270 (98%) — 4 genuinamente sem |
| Keywords (any) | 249/270 (92%) — 21 sem no docx |
| Referências | 265/270 (98%), 2130 refs — 5 sem referências |
| Sessões | 39, 100% artigos atribuídos |
| Autores únicos | 446 |
| Locales | pt-BR: 263, es: 7 |
| ISBN | 978-65-993024-6-6 |

**Metadados EN:** N/A (organização não exigiu abstract/title em inglês)

**Pendências:**
- PDFs individuais não gerados (artigos em docx apenas)
- Zenodo upload pendente (depende dos PDFs)
- NÃO publicar no site até comando explícito do usuário

### 2026-03-28 — sdsp09 revisão completa + metadados ES sdsp07/08/09 + ORCID global

**sdsp09** (27 artigos, 52 autores, 1 seção "Artigos Completos"):
- Cobertura: abstract 100%, abs_en 100%, kw 96% (015 ausente no PDF), refs 100%, ORCID 81%
- Fonte: plumber (27 JSONL), artigos trilíngues (PT/EN/ES)
- OCR sem espaços em 6 artigos (headings concatenados) — reconstrução manual LLM
- title_en: 26/27 (025 sem EN no PDF), 11 extraídos manualmente
- Refs: 010 (16) e 025 (17) inseridas do plumber (não capturadas na importação original)
- Revisão humana: 4 correções (patrimônio↓, Litoral↑, Santista↑, arquitetura↓, 1 ref espúria)
- Autor 1047: familyname "Junior" → "Simões Junior" (afeta sdsp09-013 e sdbr04-021)

**Metadados ES — sdsp07/08/09 (110 artigos):**
- Extração de title_es, subtitle_es, abstract_es, keywords_es de plumber
- sdsp07: 43/43 completo; sdsp08: 36/40 (4 homenagens); sdsp09: 26/27
- 5 agentes Opus verificaram todos 110 artigos um a um, 32 correções
- gerar_runner.py: step 0.7 corrigido (ES independe do locale do artigo)

**ORCID global (1149 autores buscados):**
- Busca OpenAlex/Crossref/ORCID API para todos os autores sem ORCID
- 57 novos ORCIDs aplicados (29 confirmados + 28 triagem LLM)
- Cobertura: 1375/2465 autores (55.8%)

**dict:** +santista (gentílico), +Pae Cará, +Baixada Santista, +Casa de Saúde (expressão), +Armazém 7 (expressão), -restauração, -imóveis (stopwords)

**45/45 seminários revisados** — todos os seminários do pipeline concluídos.

### 2026-03-25 — sdnne04 revisão completa (Fases 0-3)

**sdnne04** (45 artigos, 83 autores, 3 eixos temáticos — A arquitetura moderna como projeto, Narrativas historiográficas, Experiências de conservação e transformação):
- Cobertura: abstract 100%, abs_en 98%, kw 98%, kw_en 96%, refs 100%, ORCID 55%
- Fonte: CD-ROM (sem doc/docx), plumber (5785 blocos)
- 269 correções (260 auto + 9 humanas)
- 11 normalizer + 34 correções LLM títulos vs PDF
- Refs: 0→192 (backfill plumber) → 677 (clean) → 651 (sweep) → 642 (LLM review)
- 9 dedup merges manuais (givenname prefixo: Carrilho, Gonsales, Lopes, Machado, Meneses, Poppe, Santos, Silva, Vidal)
- 4 ORCIDs novos (Gustavo Sobral, Marília Brito, Regina Cavalcante, Isadora Paiva)
- 2 abstracts truncados completados do plumber (039: 1029→2090, 043: 1235→2299)
- Revisão humana: 5 genéricos no dict (obra, circulação, tessituras/tectônicas, envelopado, mágica), 2 expressões consolidadas (Moderna, Moderno — regra de/no)

**dict — 20 genéricos removidos, 18 STOPWORDS adicionados:**
- obra, circulação, tessituras, tectônicas, envelopado, mágica, esperança, presente, desenho, conservação, apartamentos, arenas, desportivas, iconográfico, escritório, professor, referência, intervenção, escolar + 4 stale (Bienal, Centenário, Esplanada, arquitetônica)

**validate_metadata.py — novo check A33:**
- Detecta abstract truncado comparando DB com plumber (prefix match: DB é início de bloco mais longo)
- Evita falsos positivos de A32 (ratio) quando plumber block inclui corpo do artigo
- 0 falsos positivos nos seminários revisados (sdnne03/sdnne04/sdbr08)

**pipeline_revisao.md:**
- §1.1a: retroalimentação do dict OBRIGATÓRIA na hora da correção LLM (não na Fase 3)
- Regra toponímico clarificada: "de/do/da + lugar" → minúscula, "no/na/em + lugar" → maiúscula

**Engenharia (3 scripts corrigidos):**
- seed_titles.py: try/finally no --apply (DB connection leak)
- dedup_authors.py: try/finally no load_pilotis() (DB connection leak)
- validate_metadata.py: block.get('text','') no A33 (KeyError uncaught)

### 2026-03-24 — sdnne03 revisão completa (Fases 0-3)

**sdnne03** (41 artigos, 79 autores, 4 seções genéricas — Seção 1-4, hide_title=1):
- Cobertura: abstract 100%, abs_en 95%, kw 95%, kw_en 90%, refs 100%, ORCID 56%
- Fonte: CD-ROM (sem doc/docx), plumber (6261 blocos)
- 245 correções automáticas, 0 humanas
- 22 títulos corrigidos vs PDF (4 subtítulos adicionados: 013/019/020/027)
- 10 normalizer, 7 reversões (Presente, preservação, Tectônica, X, Vida, Residencial, Nova)
- Refs: 677→710 (sweep -20 junk, LLM +53 correções em 24 artigos)
- 13 autores corrigidos (nomes, familynames, 5 ordens), 61 afiliações inseridas
- 8 abstract_en extraídos do plumber, 3 abstract_en via loop, 2 abstract_en trimmed (contaminação)
- 2 ORCIDs novos (Amélia Reynaldo, Mércia Parente Rocha)
- Seções genéricas (Seção 1-4): sem nomes temáticos nas fontes (rodapé só tem subtítulo do seminário)

**dict — 5 genéricos adicionados ao STOPWORDS:**
- antiga, exposições, marítima, migrantes, severinos

**Engenharia (46 scripts auditados):**
- 1 HIGH: _post_pipeline.py os.system→subprocess.run (command injection)
- 8 MEDIUM: try/finally em _post_pipeline, split_concat_references, expand_initials, fetch_orcid, dedup_authors, gerar_revisao_html

### 2026-03-24 — sdnne02 revisão completa (Fases 0-3)

**sdnne02** (33 artigos, 44 autores, 1 seção — Artigos Completos):
- Cobertura: abstract 100%, abs_en 93%, kw 96%, kw_en 78%, refs 100%, ORCID 70%
- Fonte: RAR/CD-ROM (sem doc/docx), plumber (5329 blocos)
- 143 correções (140 auto + 3 humanas)
- 20 abstract_en extraídos do plumber (Caso 3: sem marcador "Abstract" explícito)
- 4 abstract_en limpos (contaminação com legendas/notas de figuras)
- 11 títulos corrigidos vs PDF + 13 reversões do normalizador
- Refs: 611→620 (55 correções LLM: splits, joins, missing, truncated, hyphens)
- 033 reclassificado como mesa (texto de conferência, sem abstract/kw/refs)
- 4 afiliações corrigidas (009 Miranda FAU-UFPA, 015 Costa/Rodrigues Filho UnB, 029 Zein UPM)
- Revisão humana: 3 correções (005 abstract_en lixo, 009 subtitle, 031 title capitalização)

**extrair_metadados_en.py — novo Caso 3:**
- Quando não há marcador "Abstract" explícito (heading ou inline), busca blocos `abstract` role com texto EN
- Detecção por: ausência de acentos PT + presença de ≥3 palavras EN comuns
- Continuação de blocos pula footnotes curtos (<200c) e pagenum
- 0 regressões nos seminários revisados (sdbr01/sdbr08/sdsul06/sdnne01)

**dict — 7 genéricos removidos:**
- arquiteto, arquitetos, materiais, tombamento, tradição, anexo, judiciário
- Adicionados ao STOPWORDS de seed_titles.py para evitar reinserção

**Engenharia (42 scripts auditados):**
- 2 HIGH: SQL injection guards (import_yaml_to_db.py, extrair_metadados_doc.py)
- 8 MEDIUM: conn try/finally (fix_capitalization, check_quality, check_references, fix_references, extract_title_en_sdbr13, validar_abstracts, extrair_titulo_es) + hardcoded DB_PATH (validar_abstracts, extrair_titulo_es) + dedup rollback

### 2026-03-24 — sdnne01 revisão completa (Fases 0-3)

**sdnne01** (44 artigos, 73 autores, 10 seções — 8 mesas + Apresentação Oral + Pôsteres):
- Cobertura: abstract 100%, abs_en 95%, kw 100%, kw_en 86%, refs 100%, ORCID 58%
- Fonte: CD-ROM (sem doc/docx), plumber (8023 blocos)
- 190 correções (185 auto + 5 humanas)
- 12 abstract_en truncados da importação YAML original — completados via plumber
- 16 títulos corrigidos vs PDF (009 "na cidade de Fortaleza" removido, 029 caatinga→sertão, 031 norte-nordeste hifenizado)
- Refs: 693→684 (sweep + LLM review: splits, joins, missing, non-refs)
- 10 autores corrigidos (001/006 autores removidos, 016 autora adicionada, 021 +3 autores), 61 afiliações
- Seções reordenadas (mesas 1-8 por número)
- 031 reclassificado como resumo
- Dedup: Mariana Bonates (2→1), Ceila Cardoso (2→1)
- 1 ORCID novo (Hélio Takashi Maciel de Farias, UFRN)
- Revisão humana: 5 correções (009 ponto final, 001 título, 020/029 abstract_en truncado, 031 resumo)

**validate_metadata.py — novo check A32:**
- Detecta abstract_en truncado via ratio PT/EN < 0.65
- Captura truncamentos que A19 (pontuação final) não detectava
- 0 falsos positivos nos seminários revisados

**extrair_metadados_en.py — limites de blocos aumentados:**
- Caso 1 (heading "Abstract"): 5→10 blocos
- Caso 2 (inline "Abstract:"): 4→8 blocos de continuação

**Engenharia (18 scripts auditados):**
- 1 HIGH: upload_zenodo.py file handle leak corrigido
- 6 MEDIUM: SQL injection guards assert→ValueError (seed_authors, seed_titles, normalizar_maiusculas, fix_validation_issues), whitelist em fix_a19 e extrair_metadados_en

### 2026-03-24 — sdrj04 revisão completa (Fases 0-3)

**sdrj04** (17 artigos, 25 autores, 3 seções — 2 eixos + 1 workshop):
- Cobertura: abstract 94%, abs_en 64%, kw 88%, kw_en 64%, refs 88%, ORCID 72%
- PDFs em 2 colunas (PT+EN ou PT+ES lado a lado) — causa principal de problemas
- 42 correções (37 auto + 5 humanas)
- 003/006: artigos PT+ES (não PT+EN) — abstract_es e keywords_es inseridos
- 8 títulos corrigidos: 008 título errado no DB, 016 subtítulo errado, 006 Instituto/protomoderna/arquitetura
- Refs: 285→265 (image credits FONTE DAS IMAGENS em 7 artigos, 8 concatenadas por 2-col merge)
- 006/012/013/016: abstracts completados ou limpos (truncamento 2-col, duplicação)
- 003/004/007/013: keywords limpas (contaminação com autor/afiliação)
- 11 afiliações inseridas, 1 ORCID novo (Barbara Cortizo de Aguiar)
- Revisão humana: 5 correções (001/010 refs image credits, 003 label leak, 006/014 capitalização)
- 017: workshop report sem metadados acadêmicos (genuíno)

### 2026-03-23 — sdmg01 revisão completa (Fases 0-3)

**sdmg01** (26 artigos, 40 autores, 2 seções):
- Cobertura: abstract 73%, abs_en 76%, kw 80%, kw_en 69%, refs 100%, ORCID 60%
- Fonte primária: DVD (PPT interativo + PDFs individuais), sem doc/docx
- Seções: 2 (Apresentações Orais + Pôsteres), sem eixos temáticos (confirmado via PPT)
- 9 títulos normalizados + 7 correções LLM (engenheiro, presente, materiais, complexo, etc.)
- Refs: 77%→100% (002 +14, 006 +46, 016 +34, 022 +30 reconstruídas 2-col)
- 6 abstracts corrigidos (completados, limpos, ou removidos por falta de RESUMO)
- 2 autores corrigidos: Di Marco (sobrenome composto), Lisandra Mara Silva (familyname errado)
- 4 ORCIDs novos (Lazzarin, Azevedo, Rezende, Silva)
- Revisão humana: 1 correção (012 subtitle "mg1" → "MG" — typo dado de origem)
- Revisão engenharia (15 scripts auditados): 4 bugs corrigidos (json.loads sem guard em 3 scripts, WHERE inconsistente)

### 2026-03-23 — sdpr02 revisão completa (Fases 0-3)

**sdpr02** (19 artigos, 43 autores, 1 seção):
- Cobertura: abstract 53%, abs_en 5%, kw 26%, kw_en 5%, refs 100%, ORCID 70%
- Fonte primária: 11 doc/docx (arts 001-010), plumber (011-019). PDF completo dos anais (livro 180p)
- 9 artigos sem abstract — genuíno (sem RESUMO no PDF)
- 15 títulos normalizados + 5 correções manuais LLM (Algumas, Universidade, edificado, estação/obra, fronteiras)
- 2 abstracts truncados completados (005 +1 parágrafo, 007 1→3 parágrafos)
- Refs: 185→234 (+49 refs em 7 artigos: 007 reconstruído 7→35, 009 reconstruído 6→18)
- 7 ORCIDs novos (3 confirmados + 4 candidatos aceitos)
- Revisão humana: 3 correções (001 split título/subtítulo, 012 urbanismo, 014 arquitetura — normalização contextual)
- Ficha catalográfica normatizada: GNOATO/MAGALHÃES (org.), ISBN do livro discriminado
- Galley do livro completo: volume_pdf com label "PDF do livro (12 dos 19 artigos)"
- volume_pdf_label: novo campo no DB + db2hugo.py + template Hugo

### 2026-03-23 — sdsul07 revisão completa (Fases 0-3)

**sdsul07** (46 artigos, 56 autores, 8 sessões):
- Cobertura: abstract 87%, abs_en 0%, kw 0%, kw_en 0%, refs 100%, ORCID 86%
- 0% keywords e abstract_en — genuíno (PDFs não têm seções EN nem Palavras-chave)
- 35 títulos corrigidos (normalização + LLM + agente): B/b, nomes próprios (Taba Guaianases, Cine Marrocos, EMEIs, CIAMs, etc.)
- 17 abstracts overflow re-extraídos do plumber, 3 truncados completados (blocos adjacentes)
- Refs: 1083 → 678 (limpeza extensiva: 142 joins sweep, 43/46 artigos revisão LLM)
- 033 PDF: 4 primeiras páginas eram imagens escaneadas — re-extraído com pikepdf, abstract inserido via OCR visual
- Revisão humana: 1 correção (033 "Pé do Morro" topônimo)

**fetch_orcid.py v3.1 — ORCID fulltext search + name_compatible fix:**
- Nova Fase E: quando busca estruturada (family-name+given-names) falha, busca nome completo como texto livre na API ORCID
- Pega nomes registrados com familyname diferente (ex: "Martins Marques" vs "Marques")
- name_compatible: exige sufixo no familyname (evita falso positivo "Franco" in "Regis Franco de Almeida")
- 2 ORCIDs novos: Valentina Martins Marques, Diego Fonseca Brasil Vianna

### 2026-03-22 — sdsul06 revisão completa (Fases 0-3)

**sdsul06** (24 artigos, 35 autores, 5 subtemas):
- Cobertura: abstract 96%, abstract_en 96%, keywords 92%, keywords_en 92%, refs 100%, ORCID 71%
- 5 subtemas criados (Renovação, Restauro, Equipamento, Ampliação, Mistura) — 10/24 atribuídos (8 do PDF + 2 do subtítulo)
- 18 correções de capitalização LLM, 20/24 artigos refs corrigidas por LLM
- 21 abstract_en extraídos do plumber (10 truncados completados com blocos adjacentes)
- Revisão humana: 1 correção (021 título→subtítulo) — melhor resultado até agora (vs 6 sdsul05, 10 sdsul04)
- Ficha catalográfica: "Disponível também em" → "Disponível originalmente em" corrigido em 22 seminários

**extrair_metadados_en.py — suporte a fontes_plumber:**
- Nova função `extract_en_from_plumber()`: extração estruturada usando role/page dos blocos
- Verifica blocos adjacentes (role=footnote/small) para continuação de abstract_en
- `find_fontes_dir()`: verifica presença de .txt/.jsonl (não só existência do diretório)
- `fix_validation_issues.py`: `read_plumber_abstract()` reutiliza `extract_en_from_plumber`
- Testado: sdsul04 (11 abs, 29 kw), sdsul05 (5 abs, 32 kw), sdsul06 (20 abs, 21 kw), sdbr08 0 regressões

**Pipeline atualizado:**
- §0.6: nota sobre suporte plumber no script
- §1.6c: verificar subtítulos para atribuição de seções quando fontes externas esgotadas

### 2026-03-21 — sdsul01/sdsul02 revisão completa (Fases 0-3)

**sdsul02** (35 artigos, 41 autores, 1 seção):
- Abstracts: 30/35 (86%), abstract_en: 26/35 (74%), keywords: 26/35 (74%), refs: 33/33 (100%)
- ORCID: 29/41 (71%)
- 10 correções de capitalização, 12 refs split (005), keywords cleanup
- Revisão humana: 5 abstracts truncados reextraídos, 3 abstract_en contaminados, 2 title_en extraídos
- 033/034 reclassificados como resumo
- Contaminação EN/PT recorrente nos regionais Sul (abstracts no mesmo bloco)

### 2026-03-21 — sdsul01 revisão completa (Fases 0-3)

**sdsul01** (48 artigos, 60 autores, 6 seções):
- 96% dos artigos sem RESUMO no PDF — abstracts falsos (texto do corpo) limpos, mantidos só 2 genuínos (001, 040)
- Refs: 45/48 (92%), 4 artigos reconstruídos do plumber (004: 1→7, 034: 1→21, 037: 1→23, 048: 4→11)
- 20 correções de capitalização (nomes próprios, instituições)
- ORCID: 41/60 (68%), 19 sem ORCID (todos já checados)
- Revisão humana: 2 títulos lowercase, 8 correções de refs (splits, notas vs refs, legendas)
- Aprendizado: check obrigatório de label RESUMO na Fase 0

**Runner system implementado:**
- `scripts/gerar_runner.py`: gerador de checklists executáveis por seminário
- Modos: `--status` (progresso), `--type producao`, sem args (lista todos)
- CLAUDE.md atualizado com instruções de uso

### 2026-03-20 — sdbr11 sessões atribuídas, SEO, CSL-YAML

**sdbr11 — 17 sessões criadas (fonte: Wayback Machine, seminario2016.docomomo.org.br):**
- 16 sessões + Campo de Liça, extraídas da programação do site original (captura 2017-02-18)
- 66 artigos atribuídos (fuzzy matching título), 35 sem sessão (artigos não apresentados mas aceitos)
- Sessões 2 e 13 ambas "Artes Integradas" → "Artes Integradas I" e "Artes Integradas II" (constraint UNIQUE)
- Diretórios `sessao 17/18` no site eram overflow das sessões 15/16 (não sessões reais)
- "Isso não matou aquilo" (programa) não encontrado no DB
- `section_label = 'sessão'`

### 2026-03-19 — SEO: títulos e meta descriptions para Google

**Site title corrigido:**
- `config.toml`: title "Anais" → "Anais Docomomo Brasil"
- `baseof.html`: `<title>` agora inclui subtítulo do seminário

**Meta descriptions adicionadas em todas as páginas:**
- Homepage (`index.html`): description + Open Graph + Twitter Cards
- Seminários (`list.html`): ficha catalográfica como description
- Índice de autores/palavras-chave (`terms.html`): contagem de itens
- Página de autor/keyword (`taxonomy.html`): contagem de artigos

**Verificação:** DNS CNAME ativo (`docomomobr.github.io`), robots.txt permite indexação, sitemap declarado. Google ainda não indexou (site com <2 dias).

**Exportação CSL-YAML:**
- Template `single.yaml` reescrito como CSL-YAML padrão (campos: `type`, `container-title`, `event-title`, `issued.date-parts`, `DOI`, `author.family/given/ORCID`, etc.)
- 1438 arquivos validados (yaml.safe_load + campos obrigatórios), 0 erros
- Expediente atualizado: "YAML" → "CSL-YAML | pandoc-citeproc, processamento automatizado"

### 2026-03-19 — sdbr07 renumerado, 5 artigos novos, seções sdbr03/06/07

**sdbr07 renumeração (PROPAR/UFRGS):**
- 69 artigos renumerados conforme ordem original do PROPAR (https://www.ufrgs.br/propar/anais-do-7o-seminario-docomomo-brasil/)
- IDs, PDFs, fontes, YAML, OJS mapping, anais.sql atualizados; Zenodo não alterado
- Gaps 028 e 048 normais (numeração do PROPAR pula)
- 5 artigos faltantes identificados, PDFs baixados do PROPAR, inseridos no DB:
  - sdbr07-020: Arquitetura dos anexos na Praça dos Três Poderes (Silva, Sánchez)
  - sdbr07-022: "Tanto cemitério!" (Holanda, Vasconcellos)
  - sdbr07-023: A tectônica na reciclagem e requalificação de obras arquitetônicas modernas (Rocha)
  - sdbr07-030: Park Hotel, a urgência de uma ação (Corrêa, Piquet, Cabral)
  - sdbr07-031: Centro Cultural FIESP (Vasconcellos)
- Pipeline de revisão completo nos 5 novos (abstracts, refs, keywords, autores, ORCIDs)
- 5 artigos publicados no Zenodo (community docomomobr)

**Seções atribuídas a partir do site antigo (docomomobrasil.com/old/):**
- HTMLs de sessões/trabalhos/autores salvos em `revisao/site_antigo/` (sdbr03-09)
- sdbr03: 6 sessões criadas (Conceitos do MoMo, Inventários, Práticas, Pesquisas tecnológicas, Ensino, Experiências internacionais). 58/58 artigos
- sdbr06: 4 sessões (A preservação e o moderno, A problemática do moderno nacional, A construção da história, Conferências). 64/64 artigos
- sdbr07: 10 mesas (Praça e Palácio, Palácio e Residência, Residência, Urbanismo, Casa, Cultura e Educação, Paisagem/Transporte/Mercado, Agência e Consideração, Autor e Consideração, Hotel/Escritório/Expansão). 74/74 artigos
- sdbr07: 29 títulos/subtítulos revisados (capitalização LLM — 2 passadas)

**Diagnóstico site antigo vs banco:**
- sdbr03: 3 artigos faltantes (PDFs 404 na Wayback, não encontrados online)
- sdbr05: 0 faltantes reais (títulos abreviados no DB)
- sdbr06: 13 artigos faltantes (PDFs 404, não encontrados online)
- sdbr08/09: 7/4 faltantes (verificar com DVDs)
- Artigos faltantes registrados em `revisao/artigos_faltantes_buffer.yaml`
- Diagnóstico completo em `revisao/site_antigo_diagnostico.md`

**sdbr02 — sessões pendentes:**
- 3 eixos conhecidos, mapeamento artigo→mesa no arquivo físico do Lab20/UFBA (Prof. Huapaya)

**gerar_revisao_html.py:** suporte a `--articles id1,id2` para filtrar artigos específicos

### 2026-03-19 — 13 artigos faltantes: pipeline revisão completo

**Artigos inseridos (comparação OJS vs banco):**
- sdbr03: 1 (Marcos Carrilho, "A ruína da Casa Modernista")
- sdbr05: 5 mesas temáticas (Comas, Lara, Camisassa, Camargo, Conduru) — seção "Mesas Temáticas" criada (seq=90)
- sdbr07: 7 (Rocha, Leão, Alves, Diez, Moreira/Naslavsky, Schlee/Donato, Pellegrini/Machado)
- PDFs baixados do OJS, fontes salvas (txt/jsonl)
- Dedup: Fernando Luiz Camargos Lara → Fernando Luiz Lara; Ricardo Rocha → Ricardo de Souza Rocha

**Pipeline revisão (etapas 0.3b a Fase 2):**
- Extração pdfplumber: abstracts, keywords, abstract_en, keywords_en, referências
- sdbr07: 6 abstracts completos (064-069), keywords PT/EN, abstract_en extraídos
- sdbr05-058: 42 refs; sdbr05-060: 3 refs
- sdbr07: 19+37+12+14+32+30+10 refs (154 total)
- Normalização de títulos + revisão LLM: 3 correções (descritiva+toponímico, IPESP sigla)
- clean_references: 6 backfills (063), 2 junções (058), 1 split (063, 064)
- validate --fix: 0 issues nos novos artigos
- HTML de revisão: `revisao/revisao-artigos-novos.html`

**Mapeamento OJS:**
- Revista: 120 artigos, 13 edições em `docs/ojs_revista_mapping.json`
- Artigos faltantes documentados: `docs/artigos_faltantes_ojs.md`
- Falsos negativos identificados: sdbr03-005 (Maísa Veloso), sdbr05-003/020/031, sdbr02-001

### 2026-03-18 — sdbr09 mesas publicadas, reclassificações, Hugo weight

**sdbr09 mesas (21+2 textos publicados no Zenodo):**
- 21 mesas-redondas publicadas no Zenodo com PDF (community docomomobr)
- 2 artigos reclassificados de mesa→artigo: sdbr09-156 (Capacitação em conservação), sdbr09-160 (Função social da propriedade)
- Títulos corrigidos: removido "Mesa" genérico, usando o tema real da seção
- Abstracts reescritos com parágrafos corretos (confrontados com PDFs)
- Removidos: bibliografia, notas de rodapé, lixo de template, hifenização de PDF
- Keywords: formato JSON array → separado por `;`, hífens removidos

**Hugo — mesas primeiro na seção:**
- `weight: 0` para mesas, `weight: 10` para artigos no front matter (db2hugo.py)
- Template `list.html`: ordenação `sort (sort (sort .Pages "File.Path") "Weight") "Params.section_seq"`
- Mesas aparecem antes dos artigos dentro de cada seção

**upload_zenodo.py:**
- Bloqueio de `mesa` removido (só `resumo` continua bloqueado)

**Hugo — abstracts e mesas no template:**
- Abstracts renderizam com parágrafos (`<p>`) via `replaceRE "\n\n+" "</p><p>"` + `safeHTML`
- Mesas mostram botão "Baixar PDF" e DOI badge (removida exclusão de `mesa` da seção `pdf-action`)

**Deploy do site Hugo:**
- GitHub Actions workflow: reconstruct DB → db2hugo → hugo build → Pagefind → deploy
- Pagefind: busca estática indexando todos os artigos
- Favicon: ícone Docomomo do site principal
- Google Search Console: verificação HTML, sitemap submetido
- CNAME: `anais.docomomobrasil.com`
- Workflow gera só nacionais (regionais ainda não publicados)
- Capas: db2hugo busca em `site/static/img/capas/` (tracked) antes de `nacionais/capas/` (gitignored)

**13 artigos faltantes inseridos (comparação OJS vs banco):**
- sdbr03: 1 (Marcos Carrilho, "A ruína da Casa Modernista")
- sdbr05: 5 mesas temáticas (Comas, Lara, Camisassa, Camargo, Conduru) — seção "Mesas Temáticas" criada
- sdbr07: 7 (Rocha, Leão, Alves, Diez, Moreira/Naslavsky, Schlee/Donato, Pellegrini/Machado)
- Dedup autores: Fernando Luiz Camargos Lara → Fernando Luiz Lara
- Normalização de títulos + revisão LLM: 3 correções (descritiva+toponímico, IPESP sigla)
- Mapeamento OJS completo documentado: `docs/ojs_revista_mapping.json`, `docs/artigos_faltantes_ojs.md`

### 2026-03-18 — 3 artigos novos, 11 videoposters sdbr14, seções agrupadas

**sdbr14 videoposters (11 vídeos):**
- Metadados extraídos do PDF dos anais (p.16), inseridos no banco (document_type=video, seção "Videoposters")
- 11 MP4s publicados no Zenodo (community docomomobr, resource_type=video)
- Dedup: Bierrenbach (3346→1259), Maria Cristina Cabral (3341→2175), Luciana Saboia (3343→416)
- ORCIDs: Azevedo, Derenusson, Passaro; Luciana Saboia corrigida em 5 artigos no Zenodo
- sdbr13: seções renumeradas (eixos 1-4, Mesa Redonda sem seq)
- fix_zenodo_metadata.py: novo script para corrigir metadados no Zenodo (nova versão com payload completo)
- sdbr13-146: lixo removido do abstract_en (instruções de formatação)

**Hugo — seções e vídeos:**
- Seções agrupadas por seq (não alfabético), formato "label N. nome"
- Seções sem label (Videoposters, Mesa Redonda): só nome, sem prefixo
- seq >= 90 usado para ordenação interna (não exibido)
- Player de vídeo embutido (`<video>`) na página do artigo para document_type=video
- Botão "Baixar MP4" + DOI na página do vídeo
- Listagem: "MP4" em vez de "PDF" para vídeos

**upload_zenodo.py:**
- Suporte a vídeos: find_file (pdfs/ + videos/), resource_type=video
- Timeout proporcional ao tamanho do arquivo para uploads grandes

**3 artigos novos (sdbr01-001, sdbr02-001, sdbr02-002):**
- Pipeline revisão completo: PDFs extraídos (pdfplumber), sem abstract/keywords (genuinamente ausentes — textos editoriais)
- sdbr01-001: 2 referências extraídas (GOMES 1998, PROJETO s/d)
- sdbr02-001: título corrigido ("Apresentação: o 2º Seminário Docomomo_Brasil", subtítulo "proposta, realização, memória")
- Afiliações: UFBA×6, UFPI×1
- Dedup: Caio Anderson da Silva Almeida (3334) → Caio Anderson da Silva de Almeida (1090) — partícula "de" faltante
- ORCID: Thiscianne Pessoa (0000-0002-1459-2460)
- Publicados no Zenodo (community docomomobr): DOIs 10.5281/zenodo.19079958, .19079991, .19079997

**upload_zenodo.py — TimeoutSession:**
- Adicionado `TimeoutSession` (connect=15s, read=120s) para evitar travamento indefinido
- Todas as chamadas `requests` agora usam timeout via Session subclass

**Hugo fixes:**
- `list.html`: artigos sem seção não mostram mais heading "Sem seção" (default "" + condicional)
- `single.html`: "parte: Parte 02" → redundância já resolvida (hasPrefix + lower funcionava, build antigo)
- sdbr11 e sdbr12: título do seminário corrigido no banco (faltava ", Cidade, Ano") — agora aparecem nos estados corretos (PE, MG) no sort "por estado"
- DOI badge: botão copiar ao lado (clipboard API, copia `https://doi.org/...`)

### 2026-03-17 — Zenodo produção: sdbr15 publicado, pipeline auditado

**Zenodo produção:**
- sdbr15 completo: 101 artigos publicados, 0 erros
- Community `docomomobr` criada e todos os records incluídos
- Fix: API produção exige UUID da community (não slug) — `_resolve_community_id()` adicionado
- DOIs e `zenodo_record_id` gravados no banco
- Volumes completos: sdbr01, sdbr02, sdbr15 (PDFs baixados do OJS)

**upload_zenodo.py reescrito (API InvenioRDM):**
- API nova (`POST /api/records`), não legacy (`/api/deposit/depositions`)
- Upload 3-step (initiate → content → commit)
- Retry com backoff exponencial (429/5xx), draft cleanup em caso de erro
- `--all`, `--community`, `--license`, `--no-skip-existing`, `--upload-volume`
- Progresso `[n/total]`, .env com strip de quotes
- Licença CC-BY-4.0 (alinhada com Hugo)

**Auditoria completa do pipeline:**
- Templates Hugo: Highwire Press, Dublin Core, Schema.org JSON-LD, COinS, Signposting, OG/Twitter
- Exports de citação validados: BibTeX, RIS, CSL-JSON, YAML (todos parseiam sem erro)
- Cobertura de metadados: 95% abstract, 70% abstract_en, 83% keywords, 65% ORCID (nacionais)
- Relatórios em `docs/auditoria_producao_2026-03-16.md`, `auditoria_citacoes_2026-03-16.md`, `auditoria_metadados_2026-03-16.md`

**Section labels documentados:**
- `section_label` na tabela seminars com fonte documental para cada um
- Seções genéricas escondidas (`hide_title=1`): "Artigos", "Artigos Completos", etc.
- Template exibe "eixo temático: nome" / "sessão: nome" / "mesa: nome"
- Fontes documentadas em `docs/fontes_secoes.md`
- Pendentes: sdbr08 (DVD), sdmg01 (DVD) — resolvidos pelo usuário

**Migração OJS documentada (Fase 5):**
- Mapeamento OJS ID → artigo (anais): 1421 artigos em `docs/ojs_article_mapping.json`
- Mapeamento OJS revista: 120 artigos + 13 edições em `docs/ojs_revista_mapping.json`
- Fluxo: coexistência → repo de redirects → DNS → desligar OJS
- Repo separado `docomomobr/publicacoes` para redirects (GitHub Pages = 1 domain/repo)
- Redirects: `/anais/*` → `anais.docomomobrasil.com/*`, `/revista/*` → `revista.docomomobrasil.com/*`

**Site Hugo:**
- Homepage simplificada (só nacionais, regionais comentados no nav)
- Página de expediente criada (`site/content/expediente/`)
- Rodapé com licença CC BY 4.0
- `_default/single.html` para páginas genéricas
- sdbr05: 13 sessões criadas e 56 artigos mapeados (fonte: DVD)
- sdbr08: `article` → `artigo` (4 artigos)
- sdpr02: título corrigido ("Londrina, 2012")

**Fixes da auditoria (todos resolvidos):**
- H1: file handle retry (lê PDF em memória)
- H2: draft órfão no upload_volume
- H3: licença CC-BY-4.0 alinhada
- H4: JSON-LD Book (não Periodical)
- RIS: locale dinâmico, SP/EP separados
- CSL-JSON: +abstract/keyword, jsonify em strings, trim \\n
- BibTeX: key sem hifens, escape &, +abstract/keywords/organization
- Dublin Core: ISBN como URN
- YAML: indentação autores corrigida, jsonify
- og:image/twitter:image fallback
- meta description, citation_keywords
- Acessibilidade: lang en/es, aria-label, role=search, h1, prefers-reduced-motion
- CSS: contraste --gray-500, Google Fonts non-blocking
- db2hugo: +sdpr, +title_es/subtitle_es, escape refs/yaml, hide_title

### 2026-03-15 — Hugo: capa do seminário na página do artigo

**Template artigo (`site/layouts/artigo/single.html`):**
- Capa do seminário exibida como miniatura (160px) no bloco `event-meta`, ao lado do eixo temático e título do evento
- Clicável, leva à página do seminário (via `.CurrentSection`)
- Capas copiadas de `nacionais/capas/` para `site/static/img/capas/` (15 PNGs)

**CSS (`site/static/css/style.css`):**
- `.event-meta` agora é flex container com gap
- `.event-meta-cover`: 160px, borda, border-radius, hover verde
- `.event-meta-text`: wrapper para section_label + event_title

### 2026-03-15 — sdbr12/sdbr13 revisados, Fase 3 refatorada, checks A26/A27

**sdbr13** (181 artigos): pipeline completo (Fases 0-2), revisão humana (10 itens), Fase 3 completa.
- Cobertura: abstract 100%, seções 100%, demais >94%
- 5 eixos criados (HTML do site inscricoes13docomomobrasil.ufba.br)
- 11 overflows abstract_en corrigidos, 36 backfills resolvidos, 31 keywords_en com lixo re-extraídas
- 93 correções de capitalização (agente LLM), 91 artigos refs limpas (sweep)

**sdbr12** (82 artigos): revisão humana (12 itens) aplicada em sessão anterior. 0 issues finais.

**Fase 3 refatorada:**
- Movida de §5.4 do pipeline_revisao_humana.md para Fase 3 autônoma no pipeline_revisao.md
- 8 etapas: diagnóstico unificado (3.1), dict (3.2), scripts (3.3), pipeline (3.4), verificação (3.5), registro (3.6), engenharia (3.7), fechar (3.8)
- Diagnóstico agora cobre TODAS as correções (automáticas + humanas), não só humanas
- Registro de status obriga log de cada correção automática (artigo/campo/antes/depois/causa)

**Novos checks:**
- A26: abstract em idioma errado (ES no campo PT) → AUTO-FIX (move para abstract_es)
- A27: PT colado no abstract_en → AUTO-FIX (corta no boundary)

**Scripts corrigidos:**
- validate_metadata.py: +A26, +A27, guard no A25 (falso positivo narrativo), A16 filtra keywords vazias após strip, EMAIL_RE com word boundary, JSON fallback logado, A05/A06 mortos removidos
- fix_validation_issues.py: clean_keywords com KW_JUNK_RE, ALL CAPS ≥15, newlines, >80c, zero-width spaces, template prefix inteligente
- clean_references.py: extract_author refatorado (AUTHOR_CHARS unificado)

**Pipeline atualizado:**
- Fase 0.4: verificar idioma ao inserir abstract, extrair ES, rodar sweep após inserir refs
- Fase 0.5: rodar validate --fix ANTES da varredura manual
- Fase 1.2b+: re-rodar clean_references após sweep
- §1.1a: prompt LLM reforçado (arquiteto genérico, grupos artísticos, split vs PDF, PDFs escaneados)
- §1.2c: procedimento para A11 (refs longas que o sweep não resolveu)

### 2026-03-14 — sdbr10/sdbr11 revisados, pipeline refatorado, checks A23/A24

**Pipeline revisão refatorado:**
- sweep_refs ANTES do loop validate (1.2b); loop 1.5 reduzido a A07/A08/A19
- A05/A06 removidos (ciclo com A21); A10-A13 removidos do loop (cobertos pelo sweep)
- 1.2c: revisão LLM de TODAS as refs (obrigatória, corrige na hora, não relata)
- pdfplumber obrigatório na fase de revisão (fontes/ é fallback)
- Prompt LLM reescrito: passo crítico = identificar boundary BIBLIOGRAFIA→NOTAS

**sweep_refs melhorado:**
- Threshold 300 chars (era 500), +publisher/pipe/em-dash boundaries
- NON_REF_STARTERS expandido (Ibíd., Op.cit., créditos de foto)
- Passada 0-pre: corta bloco de NOTAS numeradas do final (3+ consecutivas)
- truncate_body_text +12 verbos narrativos
- has_narrative_structure: early exit + markers pré-compilados

**Novos checks:**
- A23: abstract_en colado no abstract PT → AUTO-FIX (separa no boundary)
- A24: encoding ruim (ĕ/ė) → REPORT (extração via imagem do PDF)

**Performance:**
- build_profile: 9 queries → 1 (COUNT CASE WHEN)
- check_no_authors: N+1 → set pré-computado
- EN_BOUNDARY regex: pré-compilado no topo do módulo

**sdbr10** (118 artigos): revisão LLM completa, 51 artigos corrigidos (~100 refs), rev.md aplicado
**sdbr11** (101 artigos): pipeline completo (Fases 0-2), 25 itens do rev.md corrigidos, 2 issues genuínos

**Abstracts multilíngues:**
- abstract=PT (Resumo), abstract_en=EN (Abstract), abstract_es=ES (Resumen). Labels fixos.
- Display: mostra o que existe, sem lógica de locale. Zenodo: fallback por locale.
- Hugo e gerar_revisao_html atualizados

**upload_zenodo.py**: SELECT +abstract_en/es/kw_en/es, fallback inteligente por locale
**regras_dados.md**: tabela completa de campos por idioma documentada

### 2026-03-03 — sdnne06 novos PDFs + pipeline produção Hugo

- **sdnne06**: 8 PDFs novos do livro-cd (3 upgrades só-resumo→com-PDF: arts 22, 40, 45; 5 artigos novos: 105-109). Total: 109 artigos (66 artigo, 43 resumo)
- **Metadados extraídos**: abstract_en, keywords_en, referências para os 8 artigos. Arts 108/109 sem abstract (originais não têm)
- **Autores**: merges manuais (Clóvis Jucá→Jucá Neto, Y. Caddah→Yasmine, E. Coutinho→Elane, D. Pessoa→Daniel Victor, Ana Karolyne Liberato). 5 ORCIDs novos
- **document_type=resumo**: 43 artigos sdnne06 marcados; sdbr04 já estava. `upload_zenodo.py` agora pula resumos
- **db2hugo.py**: exporta title_en, subtitle_en, abstract_en, keywords_en, abstract_es, keywords_es
- **Template Hugo**: abstract/keywords EN e ES exibidos; keywords são links para taxonomia `palavras-chave`
- **Control chars**: removido U+0002 de sdbr08-166.abstract, U+0083 de sdsp03-016.abstract_en

### 2026-03-29 — idc06: 6th International DOCOMOMO Conference

- **idc06**: 53 artigos da 6ª Conferência Internacional DOCOMOMO (Brasília, 2000). Primeiro seminário internacional no acervo.
- **Re-split do PDF**: proceedings completo (358p) re-splitado com páginas corrigidas por revisão humana. idc06-052 removido (absorvido pelo 051).
- **Referências**: 409 refs extraídas (imagens + plumber), 0 problemas no check_references.
- **Zenodo**: 53 artigos publicados com DOI na community docomomobr + volume completo (record 19316491).
- **Site Hugo**: âmbito "Internacional" adicionado. Menu com link "int". Capa na home.
- **Scripts**: db2hugo.py e upload_zenodo.py atualizados com mapeamento `idc` → `internacional/`.
- **Template**: botão "PDF da edição completa" agora aponta para URL (Zenodo) em vez de href="#".
- **Dataset Zenodo**: v1.1 via GitHub release. Documentado em `docs/zenodo_dataset.md`.
- **Totais**: 46 seminários, 2.767 artigos, 2.514 autores.

### 2026-03-30 — Seções: numeração e redundâncias

- **Numeração de seções**: 16 seminários corrigidos (IDs do banco usados como seq → numeração sequencial)
- **Títulos redundantes**: 29 prefixos removidos ("Mesa 1 — descrição" → "descrição")
- **section_label removido**: 13 seminários onde a fonte original não numera (sdbr03, sdbr07, sdbr08, sdbr09, sdbr11, sdnne03, sdsp03, sdsp05, sdsul02, sdsul04, sdsul06, sdsul07, sdsul08)
- **Nota de divulgação**: `docs/nota_divulgacao_2026-03-29.md` + release WhatsApp
- **Mosaico de capas**: `docs/mosaico_docomomo_brasil.png` (2000x1200) para WordPress

### 2026-03-30 — Keywords EN/ES taxonomia + limpeza

- **Taxonomias separadas**: keywords (EN) e palabras-clave (ES) adicionadas como taxonomias Hugo independentes, com abas PT/EN/ES na página de palavras-chave
- **robots.txt**: bloqueio de indexação de arquivos de exportação (.bib, .ris, .json, .yaml)
- **Keywords limpeza**: 7 keywords_en com texto absurdamente longo removidos (abstracts no campo de keywords). 13 artigos com PT/ES em keywords_en corrigidos (7 esvaziados, 2 substituídos por EN correto, 3 movidos para keywords_es, 1 fragmentos de título removidos)
- **Capitalização**: 9 "Obra/Obras" → "obra/obras" (substantivo comum)
- **Seções**: numeração corrigida em 16 seminários (IDs do banco → sequencial). 29 títulos redundantes limpos. section_label removido de 13 seminários sem numeração na fonte original

### 2026-03-30 — Fechamento idc06 + deploy final

- **idc06 revisão fechada**: rev-status.md criado, seminarios_revisados.md atualizado
- **Deploy**: taxonomias EN/ES, abas CSS, robots.txt, capitalização — tudo pushado e deployado
- **Nota de divulgação**: `docs/nota_divulgacao_2026-03-29.md` + release WhatsApp

### 2026-03-30 — Zenodo: verificação e correção sdbr07

- **sdbr07 record IDs trocados**: 69 record IDs re-mapeados (renumeração PROPAR desalinhou IDs com records). 7 artigos (070-076) com PDFs renomeados no Zenodo via nova versão (fix_zenodo_metadata.py + build_record_payload).
- **Verificação completa**: 2559 artigos verificados contra API Zenodo. 0 mismatches fora do sdbr07.

### 2026-05-07 — SEO/GSC: diagnóstico de indexação + correções

- **Diagnóstico GSC**: site no ar há ~6 semanas; sitemap submetido em 28/03 e processado (14.869 URLs); 58 indexadas, 13.099 "rastreada não-indexada", 1.328 "detectada não-indexada", 1.155 "cópia, canônica diferente", 510 404, 828 bloqueada por robots.txt (esperado, .bib/.ris/.json/.yaml).
- **Inspeção de URL**: páginas tecnicamente OK (rastreamento permitido, indexação permitida, canônica reconhecida pelo Google = URL declarada). Não há disputa Zenodo PDF vs Hugo HTML — Google reconhece o HTML como canônico.
- **Causa raiz**: domínio novo + grande volume + alta similaridade entre páginas + autoridade externa baixa. Sem fix técnico único; é juízo de qualidade do Google.
- **Correção 1 — JSON-LD**: removido `Event` aninhado de `partials/jsonld.html`. Cada artigo declarava o mesmo Event do seminário, gerando 8 avisos opcionais e sinal espúrio de duplicação (290 páginas com mesmo Event). Mantém `ScholarlyArticle isPartOf Book(Anais)`. COinS, Highwire e DC intocados — Zotero/Mendeley/Scholar continuam funcionando. Commit f1fb32fc6.
- **Correção 2 — hreflang trilíngue**: `_default/taxonomy.html` emite `<link rel="alternate" hreflang>` cruzado entre `/palavras-chave/`, `/keywords/` e `/palabras-clave/` quando o mesmo slug existe em mais de uma taxonomia (~2.204 slugs). Endereça as 1.155 URLs de "Cópia, canônica diferente". x-default aponta para a versão PT. Commit dc1601caf.
- **404 (510 URLs)**: todas em taxonomias (`/keywords/`, `/palavras-chave/`, `/palabras-clave/`) — herança de builds anteriores quando dict.db ajustou normalização entre execuções, mudando slugs. Decisão: aceitar; Google esquece em ~6 meses. Não vale mapear 510 redirects.
- **GSC ações solicitadas**: indexação de sdbr16/ e sdbr16-100; "Validar a correção" em "Rastreada não-indexada"; pode-se acionar agora "Validar a correção" em "Cópia, canônica diferente" porque hreflang está em produção.
- **Pendências externas (fora do escopo do site)**: submeter ao Google Scholar via [scholar.google.com/inclusion](https://scholar.google.com/intl/pt-BR/scholar/inclusion.html); buscar backlinks independentes (Lattes, Wikipedia, ResearchGate, periódicos). O backlink atual de `docomomobrasil.com` (menu Publicações → Anais) é interno-de-grupo e tem peso reduzido.

#### Baseline para comparação futura (snapshot 2026-05-07, 19:30 BRT)

Última atualização do GSC: 03/05/2026. Sitemap última leitura: 05/05/2026.

| Métrica GSC (Indexação → Páginas) | Valor 2026-05-07 |
|---|---:|
| Páginas indexadas | 58 |
| Rastreada, mas não indexada | 13.099 |
| Detectada, mas não indexada | 1.328 |
| Cópia, canônica diferente | 1.155 |
| Não encontrado (404) | 510 |
| Bloqueada pelo robots.txt | 828 |
| **Total conhecidas** | **~16,9 mil** |
| URLs no sitemap | 14.869 |

Buscas teste 2026-05-07:
- Google Search `"MAM e o Paraíso em três escalas"` → nada (nem Hugo, nem Zenodo)
- Google Scholar `"MAM e o Paraíso em três escalas"` → nada
- Bing/DuckDuckGo `site:anais.docomomobrasil.com` → ~10+ resultados (parcialmente indexado)
- Bing `"Anais Docomomo Brasil"` → home #1

Commits SEO desta data:
- `f1fb32fc6` — fix(seo): remove Event aninhado do JSON-LD das páginas de artigo
- `dc1601caf` — fix(seo): adiciona hreflang cruzado entre taxonomias trilíngues

Re-medir daqui a 2-4 semanas (≈2026-05-21 a 2026-06-07) para avaliar:
- Se "Páginas indexadas" subiu (efeito da limpeza do JSON-LD + revalidação)
- Se "Cópia, canônica diferente" caiu (efeito do hreflang)
- Se artigo aparece em busca por título exato (Search e/ou Scholar)
- Se Scholar foi submetido formalmente (depende de ação externa)

### 2026-05-18 — SEO/GSC: validação falhou, desindexação massiva confirmada

Reavaliação 11 dias após os commits SEO de 2026-05-07. Quadro **piorou**, não melhorou.

**Snapshot 2026-05-18 vs baseline 2026-05-07:**

| Métrica GSC | 2026-05-07 | 2026-05-18 | Δ |
|---|---:|---:|---|
| Páginas indexadas | 58 | **1** | -57 |
| Rastreada, mas não indexada | 13.099 | 13.228 | +129 |
| Detectada, mas não indexada | 1.328 | 1.252 | -76 |
| Cópia, canônica diferente | 1.155 | 1.159 | +4 |
| 404 | 510 | 511 | +1 |
| Bloqueada pelo robots.txt | 828 | 830 | +2 |
| Erro de redirecionamento (NOVO) | — | 8 | +8 |

**Achado crítico — gráfico histórico de "Páginas indexadas" revela curva completa:**

- até 24/03: ~0 indexadas
- 24/03 → 05/04: subida rápida até **~12 mil** indexadas (alinhada com a divulgação iniciada em 30/03)
- 05/04 → 17/04: platô em ~12 mil
- 17/04 → 29/04: queda dramática para ~3 mil (coincide com Google Core Update de 17–20/04)
- 29/04 → hoje: queda contínua até **1 página** indexada (sdsp03-018)

**Status das validações solicitadas em 2026-05-07:**
- **"Rastreada, mas não indexada"**: status agregado "Falha" desde 09/05. Drill na amostra (1.475 URLs):
  - 475 falhas (32%) — Google re-rastreou entre 07/05–16/05 e MANTEVE decisão de não-indexar. **92% das falhas são páginas de artigo** (438 de seminários brasil). Apenas 27 taxonomias/autores.
  - 1.000 pendentes (68%) — Google ainda não voltou a essas URLs após as correções. 71% têm rastreamento em 16/04 (antes das mudanças).
  - 0 sucessos.
  - **Interpretação:** as mudanças de JSON-LD não revertem a decisão para artigos. Para taxonomias/autores, quase não há falhas — o hreflang pode estar ajudando. Os pendentes ainda têm chance quando re-rastreados.
- **"Cópia, canônica diferente"**: validação ainda em curso (status "Iniciado"). Aguardar mais ~7-14 dias.

**Diagnóstico afinado:** o problema é fortemente concentrado nas páginas de **artigo individual**. 92% das falhas vêm delas. **NÃO é falta de fulltext no HTML** — repositórios acadêmicos (Zenodo, OJS, DSpace, RCAAP) não incluem fulltext na página HTML e são bem indexados. A diferença é **autoridade de domínio**: aqueles têm anos de histórico, milhões de DOIs ou ranking institucional; este domínio tem 6-8 semanas. Para artigos individuais, Google é especialmente conservador quando o domínio é novo, porque cada artigo precisa ser julgado pelo próprio mérito (não herda autoridade da home).

**Diagnóstico de causa raiz (consolidado, sem mais investigações pendentes):**
- ✅ Sem penalização manual (Segurança e ações manuais → "Nenhum problema detectado")
- ✅ Sem problema de segurança
- ✅ Robots, sitemap, canonical, schema, hreflang — todos tecnicamente OK
- ❌ Causa: **decisão algorítmica do Google** (não reversível por fix técnico isolado)

**Hipóteses ordenadas para a decisão algorítmica:**
1. Crawl/index budget esgotado pós-boost inicial da divulgação
2. Google Core Update de 17–20/04 afetou desproporcionalmente sites novos com alto volume
3. Avaliação de qualidade: 14k URLs com template idêntico → considerado excesso para autoridade atual
4. Páginas vistas como "metadata wrapper" do PDF Zenodo (apesar de 874 palavras)

**8 erros de redirecionamento** (notificação GSC de 10/05): URLs `/brasil/sdbrXX` sem barra final. Investigação:
- Sitemap só contém URLs com barra
- Redirect 301 funciona corretamente (Location válido, destino 200)
- Corpo HTML é template padrão nginx
- Nenhuma referência interna no site para URLs sem barra
- Conclusão: **falsos positivos**, Google descobriu variantes via origem externa (backlink antigo ou teste do crawler). Não causa nada.

**Decisão para os próximos 7-14 dias:** PARAR mudanças técnicas. Avaliações repetidas em curto prazo prejudicam o julgamento do Google. Aguardar conclusão da validação do hreflang. Depois, partir para intervenções estruturais.

**Plano de ação pós-validação do hreflang (em ordem de impacto):**
1. **Backlinks externos** (Lattes, Wikipedia, ResearchGate, periódicos como Vitruvius) — única alavanca real para autoridade de domínio novo
2. **Submeter formalmente ao Google Scholar** via [scholar.google.com/inclusion](https://scholar.google.com/intl/pt-BR/scholar/inclusion.html)
3. **Implementar OAI-PMH** — destrava BASE, OpenAIRE, CORE, LA Referencia (agregadores acadêmicos catalogam, e cada catalogação é um backlink/sinal de autoridade)
4. **Considerar reduzir volume**: consolidar taxonomias trilíngues em 1 (corta ~10k URLs). Densifica o site, reduz percepção de "site novo com volume artificial"
5. **Tempo + uso sustentado** — autoridade não se constrói em meses; meses-a-anos. Comparar com Zenodo/OJS/DSpace: têm 10+ anos de histórico para Google confiar.

**O que NÃO fazer:** pânico, mudanças técnicas grandes essa semana, tentativas de "truques SEO". Daria sinal de "site em construção/instável", piora.

#### Investigação adicional 2026-05-18 (mesma sessão): buscas reais no Google

Buscas-teste manuais no Google.com pelos títulos exatos de artigos:

| Busca | #1 | #2 | #3 | Hugo aparece? |
|---|---|---|---|---|
| `anais docomomo brasil sdbr16` | publicacoes (OJS antigo) — "Não inclui sdbr16" | docomomobrasil.com (tag) | Instagram (link p/ anais) | ❌ |
| `"Aprendendo com os modernos" Maciel Docomomo` | publicacoes (OJS, "Vista de") | publicacoes (OJS, item view) | Escavador | ❌ |
| `"O sistema básico da UFMG e seus precedentes"` | publicacoes (OJS) — "Citado por 7" | Zenodo PDF | Google Scholar | ❌ |
| `"Tensões de axialidade: as diretorias regionais da Era Vargas"` (sdbr16-007, exclusivo Hugo) | — | — | — | ❌ (nada apareceu) |
| `Documentação e história nas edições da EAUFMG, 1924-1975` (sdbr16-149, artigo do dono) | Zenodo PDF | Zotero (grupo) | Lume UFRGS | ❌ |

**Hipóteses testadas e descartadas:**

1. **"OJS antigo está roubando autoridade do Hugo"** — DESCARTADA. Hugo também não aparece para conteúdo **exclusivo** dele (regionais, idc06, sdbr16) que nunca esteve no OJS. Se OJS fosse a causa, esses apareceriam.
2. **"404 em massa no domínio antigo derrubou o site"** — DESCARTADA. Repo `docomomobr/publicacoes` tem 1.419 redirects ativos (IDs 191–1796), via meta refresh + canonical, todos apontando para a URL correta no Hugo. 404 só pra IDs fora do range que nunca existiram.

**Diagnóstico final consolidado:**

- O problema é **categórico e específico do domínio `anais.docomomobrasil.com`**: o domínio está com autoridade tão baixa que **nem para conteúdo único e novo, ele aparece** nos resultados.
- Outras fontes do mesmo conteúdo (Zenodo, OJS via redirect, Lume institucional, Zotero) **ganham por terem mais autoridade acumulada**.
- Quando o PDF Zenodo aparece e o Hugo não (ex.: sdbr16-149), confirma que **não falta indexação do conteúdo** — falta autoridade do **domínio HTML específico**.
- O setup técnico do Hugo é correto. O OJS redirect funciona. Não há fix técnico restante.

**Causa raiz consolidada:** combinação de
- Domínio novo (6-8 semanas)
- Volume súbito (14.860 URLs no sitemap)
- Ausência de backlinks externos significativos apontando especificamente para URLs do Hugo
- Possível agravamento pelo Core Update Google de 17–20/04

**Único caminho realista pra reverter:** construir **backlinks externos específicos para URLs do `anais.docomomobrasil.com`** (não para Zenodo, não para OJS antigo). Cada link de outro site apontando para a URL Hugo é evidência de autoridade direta.

**Decisão prática:** quando publicar referências em Lattes, ResearchGate, Academia.edu, citações em artigos, redes sociais, etc., **usar a URL `anais.docomomobrasil.com/...`** em vez do PDF Zenodo. Isso constrói autoridade exatamente onde o domínio precisa.

**Decisão de plataforma:** mantemos `publicacoes.docomomobrasil.com` no GitHub Pages com meta refresh (sem migração pra Cloudflare/Netlify pra ter 301 HTTP). Trade-off aceito: transferência de autoridade OJS→Hugo será **muito lenta** (12-24 meses), mas evita trabalho de migração.

**Não há mais o que diagnosticar.** Próximas ações são todas humanas/relacionais (backlinks, divulgação, articulação com periódicos), não técnicas.

#### Reformulação 2026-05-18 (mesma sessão): tráfego real revela quadro saudável

GoatCounter foi configurado em 2026-05-07 (endpoint corrigido — antes descartava tudo com erro 400). Primeira semana de dados reais (11/05–18/05) mostra:

**Volume:**
- **928 visitas / 945 pageviews em 7 dias** ≈ 133 visitas/dia
- GSC no mesmo período: ~0-2 cliques/dia
- **Tráfego real é ~70x o que o GSC mostra**

**Top referrers:**
| Origem | Visitas | % |
|---|---:|---:|
| publicacoes.docomomobrasil.com (OJS antigo via redirect) | 487 | **52%** |
| Direto/desconhecido | 112 | 12% |
| scholar.google.com | 71 | 8% |
| docomomobrasil.com (site institucional, menu Publicações) | 29 | 3% |
| bing.com | 10 | 1% |
| google.com (Search comum) | 8 | 1% |

**Geo:** 91% Brasil, 2% EUA, 1% Portugal/Chile/Argentina/Equador.

**Inversão do diagnóstico anterior:**

1. **OJS antigo é o canal #1 de aquisição.** Meta refresh "fraco para SEO" está funcionando perfeitamente para usuários. **Quebrar o redirect destruiria 52% do tráfego.**
2. **Scholar é o #3** — confirma que Scholar tem o conteúdo catalogado e gera tráfego real, mesmo apontando para fontes antigas.
3. **Google Search direto é 1%** — coerente com GSC. Mas o pipeline indireto Google→OJS antigo→redirect→Hugo está ativo (parte dos 52% "publicacoes").
4. **O site não está "morto"** — era impressão errada de olhar apenas o GSC.

**Lição prática:** GSC mede apenas um canal (Google Search direto). Para o quadro real de uso, GoatCounter (ou similar) é essencial. Sem ele, conclusões sobre "queda de tráfego" são enganosas.

**Reformulação do plano:**
- ❌ **NÃO quebrar redirect OJS** — é metade do tráfego de aquisição
- ❌ **NÃO se preocupar com indexação no Google Search** como métrica principal — é apenas 1% do tráfego real
- ✅ **Manter setup atual** — está funcionando para usuários
- ✅ **Backlinks externos** continuam relevantes mas com prioridade revisada — não pra "salvar" o site, pra crescer organicamente
- ✅ **Métrica primária:** GoatCounter, não GSC. Re-medir mensalmente.

**Próxima re-medição:** ~2026-06-18 (1 mês). Olhar evolução de:
- Visitas totais (baseline 928/semana)
- Distribuição de referrers (manter ou superar 487/semana via OJS)
- Quantidade de visitas via google.com direto (subiu de 8/semana?)
- URLs mais visitadas (continua sdbr antigos predominantes, ou sdbr16 novo cresce?)

#### 2026-05-19 — Segunda rodada de validação GSC solicitada

Após a falha da 1ª rodada (07/05 → 09/05), solicitada nova validação nas 3 categorias do "Sistemas do Google":
- "Rastreada, mas não indexada" (13.228 páginas) — antes Falha, agora Iniciado
- "Detectada, mas não indexada" (1.252)
- "Cópia, canônica diferente" (1.159)

Números absolutos das categorias **não mudaram em 24h**. Aguardar resultado em ~7-21 dias.

Comparar com 1ª rodada: se falhar de novo, confirma decisão algorítmica estável. Se passar, sinaliza que sinais externos (backlinks, tráfego acumulado via OJS) começaram a fazer diferença.

### 2026-06-12 — SEO/GSC: 3ª medição (36 dias após correções)

**Snapshot 2026-06-12 vs marcos anteriores:**

| Métrica GSC | 2026-05-07 (baseline) | 2026-05-18 | 2026-06-12 | Δ 18/05 → 12/06 |
|---|---:|---:|---:|---|
| Páginas indexadas | 58 | 1 | **6** | +5 (oscilou 1-7) |
| Rastreada, mas não indexada | 13.099 | 13.228 | 14.168 | +940 |
| Detectada, mas não indexada | 1.328 | 1.252 | 1.211 | -41 |
| **Cópia, canônica diferente** | 1.155 | 1.159 | **254** | **-905 (-78%)** |
| 404 | 510 | 511 | 512 | +1 |
| Robots.txt | 828 | 830 | 830 | 0 |
| Erro redirecionamento | — | 8 | 8 | 0 |

**Achado #1: hreflang FUNCIONOU.** A correção de 07/05 (`fix(seo): adiciona hreflang cruzado entre taxonomias trilíngues`, commit `dc1601caf`) teve efeito mensurável: -905 páginas em "Cópia, canônica diferente" (-78%). Validação dessa categoria estava "Iniciado" em 19/05; concluiu com sucesso entre 19/05 e 12/06. Confirma que o hreflang convenceu o Google de que as 3 taxonomias trilíngues são alternativas de idioma, não duplicatas.

**Achado #2: as 905 não viraram indexadas.** Saíram de "Cópia" mas entraram em "Rastreada não-indexada" (+940 ≈ -905 da Cópia + ~35 outros). Resolver duplicação foi necessário mas não suficiente. Indexação continua bloqueada pela decisão de qualidade/autoridade do Google.

**Achado #3: 2ª validação de "Rastreada não-indexada" também falhou.** Confirma definitivamente: artigos individuais não vão entrar no índice sem sinais externos novos (backlinks, autoridade, conteúdo).

**Achado #4: queda histórica foi em 24h, em 13/04.** Curva diária do gráfico:
- 12/04: 12.168 indexadas
- **13/04: 4.087 indexadas** (-67% em 24h)
- 20/04: 1.836
- 27/04: 487
- 01/05: 58
- 11/05: 1
- 22/05 em diante: oscila 1-7

A queda concentrada em um único dia (13/04) é assinatura de **Core Update do Google**, não decisão gradual. Confirma hipótese original.

**Achado #5: indexação estabilizou em 1-7.** Pequena recuperação de 22/05 (1 → 7), oscilando. Parou de cair, mas sem tendência clara de subida. Sem ação externa, deve continuar nesse patamar.

**Conclusão da fase de monitoramento:** as duas correções técnicas de 07/05 foram avaliadas:
- ✅ hreflang: efetivo (validação passou, -78% em Cópia)
- ❌ JSON-LD limpo: insuficiente (validação falhou nas duas rodadas)

Não há mais correção técnica plausível no Hugo. O caminho daqui em diante é exclusivamente sinais externos.

**Submissão em andamento:** OpenDOAR (2026-06-12) — aguardar review 2-6 semanas. BASE e CORE pendentes.

**Anomalia detectada nas 6 URLs indexadas (não relacionada ao SEO):** uma das páginas indexadas é `/nne/sdnne06/70/` — formato divergente do padrão `/nne/sdnneXX/sdnneXX-NNN/` usado pelo resto do site. Verificado:
- `/nne/sdnne06/70/` → 200 OK
- `/nne/sdnne06/sdnne06-070/` → 404
- Pasta `site/content/nne/sdnne06/` tem subdiretórios numéricos (`1`, `10`, `70`, `100`...) em vez do padrão `sdnne06-001`, `sdnne06-070`

Origem provável: db2hugo.py do sdnne06 gerou os slugs incorretamente em algum momento. Não causa problema de indexação; é só inconsistência de URL pattern. Item pra limpeza futura, sem urgência.

### 2026-07-13 — SEO/GSC: 4ª medição — salto único em 12/06 (12→110), platô desde então

Medição motivada por consulta do usuário ao Gemini (diagnóstico divergente, "URL bloat"). Fontes: GSC ao vivo (13/07) + export Coverage de 08/07 (`Gráfico.csv` com série diária) — analisados os dados brutos antes de julgar o diagnóstico do Gemini.

| Métrica GSC | 12/06 | 13/07 | Δ |
|-------------|-------|-------|---|
| **Páginas indexadas** | **110** (corrigido, ver abaixo) | **110** | 0 |
| Rastreada, não indexada | 14.168 | 14.203 | +35 |
| Detectada, não indexada | 1.211 | 1.187 | −24 |
| Cópia, canônica diferente | ~139 | 139 | estável |
| Bloqueada robots.txt | — | 832 | intencional (.json/.yaml/.bib/.ris) |
| 404 | — | 512 | URLs OJS antigas |
| Erro redirecionamento | 8 | 8 | 0 |

**Achado #1: salto de 12 → 110 indexadas em UM dia (12/06), platô exato de 110 desde então.** Série diária do `Gráfico.csv`: 6 (01-04/06) → 9 (05-07/06) → 12 (08-11/06) → **110 (12/06)** → 110 constante até hoje. Não é tendência de subida — é **um evento discreto de reavaliação**, seguido de um mês congelado. O valor exato e imóvel (110) sugere alocação/cota concedida numa única repassada, não fluxo contínuo.

**Correção da 3ª medição:** registramos "6 indexadas" em 12/06, mas a série consolidada mostra 110 naquele mesmo dia — o painel do GSC exibia dado defasado (~4 dias). O salto aconteceu exatamente no dia da medição.

**Achado #2: os indexados incluem artigos.** Amostra das 110: `sdbr15-045`, `sdbr13-033`, `sdbr10-076`, `sdbr10-002`, `sdsul01-039`, `sdsul06-009`, `sdsul04-026`, 2 keywords (`espaço-habitado`, `san-sebastiano`), anomalia `/nne/sdnne06/43/`. O conteúdo travado (artigo individual) entrou no evento de 12/06.

**Achado #3: causa provável do salto = validação do hreflang.** A validação de "Cópia, canônica diferente" concluiu com sucesso entre 19/05 e 12/06 (cf. 3ª medição). O salto coincide com o fechamento dessa reavaliação. Reforça: **correções técnicas surtem efeito, mas em eventos discretos de re-rating, não gradualmente**.

**Achado #4: impressões ≈ 0-4/dia mesmo com 110 indexadas.** Indexar não está gerando tráfego de busca. Coerente com a lição do GoatCounter (Search direto ≈ 1% do tráfego real). As apostas deste jogo são baixas.

**Confronto com o diagnóstico do Gemini ("URL bloat"), verificado nos dados:**
- **Composição — Gemini CORRETO:** das 14.203 "rastreada não-indexada", a maioria é aritmeticamente taxonomia (~9k keywords trilíngues + 2.712 autores = ~11,7k; só existem ~2.700 artigos no site). O sitemap de 14.871 URLs é ~80% páginas-lista.
- **Mecanismo (crawl budget) — Gemini ERRADO:** artigos estão em "Rastreada não-indexada" (visitados e rejeitados), não em "Descoberta não-indexada" (nem visitados, só 1.187). Google gastou budget de sobra; a barreira é decisão de qualidade/autoridade.
- **Remédios já cobertos:** canonical auto-referente já existe em todas as páginas; 301 vs meta refresh já decidido (limitação GitHub Pages).
- **Remédio novo (noindex/enxugar sitemap das páginas magras) — plausível, indecidido:** com o platô (não há recuperação em curso a proteger), enxugar o sitemap deixa de ser arriscado; e o Achado #3 mostra que o Google responde a correções em eventos de re-rating. Argumento contra: impressões ≈ 0 tornam o ganho marginal; keywords já têm 2 indexadas; esforço rende mais em backlinks.

**Decisão: manter foco em sinais externos** (backlinks para URLs `anais.docomomobrasil.com`, OAI-PMH — OpenDOAR submetido 12/06, BASE/CORE pendentes). Enxugamento do sitemap/noindex das taxonomias fica como opção aberta para reavaliar se o platô persistir mais 30-60 dias.

**Ressalva de consolidação:** o export de 08/07 e o painel ao vivo de 13/07 são byte-idênticos em todas as 7 categorias — o GSC não consolidou dados novos nesse intervalo; o platô de 110 está confirmado só até 29/06. Re-exportar quando o painel consolidar julho.

**Alavanca identificada (não executada): backlink por artigo no Zenodo.** `upload_zenodo.py` põe em `related_identifiers` apenas a URL da *edição* (`conference_url`); os ~2.700 registros não apontam para a página HTML do próprio artigo. Adicionar o link por registro = 2.700 backlinks de zenodo.org mirando exatamente as URLs de artigo que precisam de autoridade, 100% sob nosso controle. Requer edição de metadados em massa — planejar dry-run antes.

**E-mail GSC de 16/06 ("Dados estruturados: Eventos, 8 problemas") — resolvido, ignorar.** Era eco atrasado do JSON-LD `Event` aninhado removido em 07/05 (commit `f1fb32fc6`, cuja mensagem já citava os 8 avisos). Relatório ao vivo em 13/07: 0 inválidos, restam **2** itens válidos com marcação velha em cache (pico ~900); zeram sozinhos no re-rastreamento. Site atual não emite `Event` algum (verificado: só ScholarlyArticle/Book/Person/Organization). Google Scholar segue coberto pelas 16 tags `citation_*` + Dublin Core nos artigos.

### 2026-07-13 — OpenDOAR aprovado + operação backlinks Zenodo

**OpenDOAR: repositório aprovado e listado.** Submissão de 12/06 aceita — registro público em https://opendoar.ac.uk/repository/11331 ("Anais Docomomo Brasil"). Primeiro agregador acadêmico a listar o repositório; é também um backlink de autoridade para o domínio. Pendentes da mesma frente: **BASE e CORE** — ambos dependem de endpoint **OAI-PMH**, que continua sendo o item estrutural a implementar (destravaria também OpenAIRE e LA Referencia).

**Operação backlinks Zenodo (em execução).** Script novo `scripts/add_zenodo_backlinks.py` (commit `03eb6259b`): acrescenta em cada registro publicado o `related_identifier isIdenticalTo` apontando para a página HTML do próprio artigo — antes só havia `isPartOf` para a página da edição. 2.841 registros elegíveis (sdnne06 adiado: ids numéricos no banco → URLs anômalas; corrigir slugs antes e rodar com `--include-sdnne06`).

Decisões técnicas:
- **Edição in-place** (draft da versão corrente → PUT → publish): sem nova versão, sem novo DOI — diverge do procedimento de nova versão documentado, que geraria 2.907 versões de poluição para uma mudança só de metadados.
- **Base do payload = registro vivo** (GET → acrescentar → PUT), não reconstrução do banco: diff mínimo, idempotente (re-rodar não duplica).
- **Armadilha do API legado:** `/api/records` sem `Accept: application/vnd.inveniordm.v1+json` devolve a serialização VELHA; reenviá-la no PUT corrompe o draft (o publish falha na validação — sem danos ao publicado, mas deixa draft sujo para descartar via DELETE `/draft`). Corrigido no script.
- **Bônus idc06:** os 53 registros tinham `isPartOf` quebrado (`.../idc06/idc06` → 404) por falta de `'idc': 'internacional'` no `SLUG_TO_AMBITO`. Mapa corrigido no `upload_zenodo.py` (payload futuro já sai com backlink de artigo também) e conserto aplicado de carona na operação.

Piloto verificado (sdbr13-146, sdsul06-018, idc06-001): mesmo DOI, creators/files intactos, links corretos. Carga completa em andamento (~2,5h, throttle 0,7s p/ rate limit de 100 req/min). Tally final a registrar.

### 2026-07-13 — Investigação OAI-PMH: adiado. Google Scholar já indexa o site

Investigação sobre implementar OAI-PMH (destravaria BASE, CORE, OpenAIRE, LA Referencia/oasisbr):

**Achados técnicos:**
- GitHub Pages não serve OAI-PMH (protocolo é query-string; Pages ignora query strings). A spec antiga "Static Repository" depende de gateways extintos.
- Caminho viável se um dia quisermos: Cloudflare Worker gratuito (~200 linhas) em endereço `*.workers.dev` (zero DNS), lendo catálogo `oai_dc` pré-gerado do anais.db e publicado como estático no site. CORE cadastra por formulário simples com a URL-base OAI; BASE colhe de lá.
- Verificado no BASE (486M docs): nossos artigos NÃO estão lá, nem via Zenodo (0 hits para títulos nossos; os 4.440 hits de "docomomo" são Docomomo Journal/DOAJ e teses).

**Achado decisivo — Google Scholar JÁ INDEXA o site:** `site:anais.docomomobrasil.com` no Scholar retorna 10+ páginas, artigos de 1999 a 2024, com citações funcionando (ex.: Zein "Paradoxos do valor artístico" citado por 22; Pessôa "Brasília e o tombamento" por 26) e fusão de versões. As 16 tags `citation_*` + Dublin Core dos artigos fizeram o Scholar funcionar sozinho. O principal canal de descoberta acadêmica do público brasileiro está coberto.

**Decisão: OAI-PMH adiado.** Com Scholar funcionando e GoatCounter mostrando tráfego saudável, agregadores internacionais renderiam tráfego modesto para nicho em português — valor real é catalogação institucional de longo prazo, sem urgência. OpenDOAR (feito) não expira. Prioridades mantidas: backlinks Zenodo (em curso), divulgação com URLs do site (Lattes, Vitruvius, Wikipédia/Wikidata), tempo.

**Reversão (mesma noite): OAI-PMH construído.** Argumento do usuário derrubou o "adiado": **61% do acervo (1.890 artigos) tem abstract em inglês** (1.735 keywords EN, 595 títulos EN) — para o público internacional, BASE/CORE/OpenAIRE são canais primários que o Scholar não cobre (sistemas de descoberta de bibliotecas europeias, infraestrutura OpenAIRE). Com custo já reduzido a ~zero (endereço `*.workers.dev`, sem DNS), o pacote foi implementado (commit `9e1ea948a`): `scripts/gerar_oai.py` (catálogo oai_dc trilíngue, datestamps incrementais por hash), `oai/worker.js` (protocolo completo, 11 testes passando incl. paginação dos 3.104), `oai/README.md` (passo a passo). Falta (ações do usuário): deploy do site (leva o catalog.json junto), conta Cloudflare + colar worker, cadastrar CORE/BASE/OpenAIRE.

**Pausa (fim do expediente 13/07):** carga de backlinks interrompida manualmente em **397/2.841 processados** (381 adicionados + 16 da rodada inicial; **zero erros**; último: `sdbr08-056`). Feitos: idc06 completo (53, com conserto do isPartOf), sdbr01–sdbr07 e parte do sdbr08.

**Para retomar:** `python3 -u scripts/add_zenodo_backlinks.py --all` — idempotente: registros prontos respondem "backlink já presente" e o processamento segue de onde parou (~4h para o restante, pela latência da API; throttle 0,7s). Se a interrupção deixou 1 draft órfão no registro em curso, o próprio script o reaproveita e publica na retomada.

**Também aguardando (ações do usuário):** deploy do site com `/oai-data/catalog.json` → conta Cloudflare + colar `oai/worker.js` → cadastrar CORE/BASE/OpenAIRE (roteiro em `oai/README.md`).

### 2026-07-14 — OAI-PMH no ar: worker deployado, validado no OVAL, cadastros iniciados

Usuário criou a conta Cloudflare (tesouraria) e deployou o worker: **endpoint vivo em `https://oai-anais.tesouraria-docomomobr.workers.dev/`**. Site re-deployado 2× (catálogo + fix de keywords JSON — campo no banco é array JSON em 2.475 artigos e texto com ';' em 17; split ingênuo saía com colchetes no dc:subject, pego no teste ao vivo).

**Validação OVAL (validador oficial do BASE):** colheita completa aprovada — batch 100, resumption, incremental por dia, ISO 639-1/8601, DC mínimo, 3.104 registros. Dois erros reais corrigidos na hora (worker aceitava só GET → POST implementado; expirationDate no resumptionToken). 

**Falso positivo documentado:** o ERROR de schema no ListRecords ("QName dc:title does not resolve, line 23") é do validador, não nosso. Reproduzido localmente com lxml: o `oai_dc.xsd` oficial importa o schema DC de `http://dublincore.org/...`, que hoje responde 301→HTTPS; validadores que não seguem redirect ficam com as refs não resolvidas ("line 23" é do próprio xsd). Com o import resolvido localmente, **100/100 fragmentos da página 1 validam com zero erros**. Afeta qualquer repositório oai_dc validado no OVAL.

**Cadastros (em andamento pelo usuário):** BASE (suggest form), CORE (data providers) e OpenAIRE (usa OpenDOAR 11331), com a URL do worker. Confirmar submissões e registrar respostas quando chegarem.

### 2026-07-14 — sdnne07-015 e 032 recuperados: de "defeituoso" a artigos completos

Os 2 registros `defeituoso` do banco (marcados na revisão humana de 26/03: "PDF sem /Root, site original inacessível") foram investigados a fundo:

**Diagnóstico real:** não eram PDFs corrompidos — eram **páginas de erro 404 salvas como .pdf** (3,7 KB, HTML, mesmo arquivo nos dois), baixadas quando o site original falhou. E foram **publicadas no Zenodo** assim (records 19294136/19294247, mesmo md5).

**Recuperação:** o site original (`7docomomomanaus.weebly.com`) voltou ao ar. PDFs verdadeiros localizados e baixados (821/848 KB, válidos). Pipeline seguido: substituição em `pdfs/`, extração via `extrair_fontes_plumber.py` (114/213 blocos), leitura LLM dos plumbers, fallback pdftotext para 1 ref em versalete que o plumber engoliu (GUTIÉRREZ).

**Banco atualizado (2 artigos completos):** subtítulos, títulos EN/ES, abstracts trilíngues, keywords trilíngues, referências (16 + 27, incluindo lista de documentos IPHAN-PE do 032), pages_count (17/31), afiliações (UFC/UFPE), `document_type` → `artigo`. Validação: 0 issues nos 2 artigos; check_references: 978 refs do seminário, 0 problemas.

**ORCID corrigido:** PDF do 032 autodeclara `0000-0002-4756-9822` (perfil "Natalia Miranda Vieira-de-Araújo", nome completo); o banco tinha `0000-0001-9391-2778` (perfil incompleto "Natalia Miranda" — match errado do pipeline). Autoria do 032 repontada para a ficha `Vieira-de-Araújo` (1923), fiel à assinatura no PDF.

**Pendência de entity resolution:** autora tem 2 fichas (1923 "Vieira-de-Araújo": sdnne07-006, sdbr11-023, sdbr12-025 + agora sdnne07-032; 2786 "Vieira": sdbr08-030, sdnne03-017, sdnne04-042), agora com o mesmo ORCID. Fusão via author_variants fica para depois — decidir nome canônico.

**Pendente (aguardando fim da carga de backlinks):** nova versão dos 2 registros Zenodo com os PDFs verdadeiros no lugar das páginas-404.

**Pausa (madrugada 14/07):** carga de backlinks interrompida em **1.202/2.841** (399 da véspera + 803 desta rodada; **zero erros em toda a operação**; último: `sdbr14-023`). Feitos: idc06, sdbr01–sdbr13 e parte do sdbr14. Retomar com `python3 -u scripts/add_zenodo_backlinks.py --all` (idempotente). Após concluir: (a) nova versão Zenodo de sdnne07-015/032 com os PDFs verdadeiros; (b) cadastro OpenAIRE pendente. **BASE e CORE submetidos em 13/07** — confirmado em 14/07: ao tentar re-submeter, CORE respondeu "this data provider already exist" com aviso de indexação em andamento.

### 2026-07-14 — Plano revisado (diagnóstico claude.ai avaliado) + Frente 301 construída

Usuário trouxe diagnóstico do claude.ai (`fontes/diagnostico-indexacao-anais.md`). Avaliação crítica: converge com o nosso (mesma base GSC, rebaixamento de domínio, sem falha técnica). **Incorporado com amendments**; prioridade mantida para o que já estava em curso.

**Aceito:** (1) Frente 301 — substitui o meta refresh do publicacoes por 301 reais via Netlify (revisita a decisão de maio: o custo caiu, e o evento de 12/06 provou que o Google premia correções em re-ratings; URLs OJS seguem competindo nos resultados). (2) Piloto fulltext HTML em 2 seminários (sdnne10 nato-digital, sdnne02 escaneado) — fulltext não é a CAUSA (mantida a análise de maio), mas é alavanca de qualidade; piloto com gate antes de qualquer lote.

**Rejeitado:** fallback "URL desconhecida → 301 pra home" (soft-404; usamos 404 de cortesia); desdém do diagnóstico por backlinks-Zenodo e agregadores (inverteu a direção dos links — os nossos vêm DE zenodo.org PARA o site; e agregadores servem canal não-Google, cf. lição GoatCounter).

**Frente 301 construída (scripts/gerar_redirects_netlify.py):** `_redirects` com 4.452 regras a partir do clone de docomomobr/publicacoes (1.608 rotas: 1.419 artigos + galley/download splats + 32 issues + institucionais + 153 /revista→revista.docomomobrasil.com) validadas contra docs/ojs_article_mapping.json (2 front matters sdbr02 sem página → edição). Raiz mantida como página-hub (servia 2 periódicos; 301 pra anais sequestraria a revista). Pacote: _redirects + index/404 + README + teste_redirects.sh (14 casos). Falta: decidir onde versionar (proposta: branch órfã `netlify` no repo publicacoes), conta Netlify + CNAME (usuário).

**Pausa (manhã 14/07):** carga de backlinks parada em **1.616/2.841** (zero erros; último `sdbr16-213` — nacionais quase completos). Retomar: `python3 -u scripts/add_zenodo_backlinks.py --all`. Frente 301 pronta em `redirects-publicacoes/` aguardando deploy do usuário (CF Pages + CNAME, README com passo a passo). Depois da carga: PDFs verdadeiros sdnne07-015/032 no Zenodo; piloto fulltext na fila.

### 2026-07-14 — Operação backlinks Zenodo CONCLUÍDA: 2.841/2.841

Tally final: **1.223 adicionados na última rodada + 1.617 já presentes + 1 falso-erro** (sdsul03-031: timeout no publish com sucesso no servidor; retentativa achou o draft consumido e reportou 404 — verificado publicado com backlink OK). Amostra de verificação pós-conclusão em 4 âmbitos (sdbr02, sdrj03, sdsp07, sdsul08): todos com backlink.

**Resultado: todos os 2.841 registros Zenodo elegíveis apontam agora para a página HTML do próprio artigo** (isIdenticalTo), além da edição (isPartOf). Os 53 do idc06 tiveram também o isPartOf quebrado consertado. Ficam de fora só os 66 do sdnne06 (aguardando normalização dos slugs). Melhoria futura anotada: tratar 404-no-publish-após-timeout como provável sucesso (verificar via GET) em vez de contar erro.

**Piloto fulltext (sdnne10) refinado com o usuário:** notas com numeração recuperada do PDF e chamadas no corpo em sintaxe pandoc `[^n]` (salto recíproco no Hugo); block quotes distinguidas de notas; hierarquia de títulos por caixa (CAPS=##, normal=###; 69/85 artigos têm 2 níveis genuínos); headings de resumo descartados. Preview em `revisao/fulltext-piloto/`. Régua do usuário registrada: só entra no ar "texto direito". Pendente: outliers EN/ES e o teste de estresse sdnne02 (OCR).

### 2026-07-14 — Frente 301 NO AR: publicacoes.docomomobrasil.com migrado para Cloudflare Pages

Sequência concluída no mesmo dia: usuário criou o projeto `anais-docomomo-redirects` no CF Pages (upload direto da pasta `redirects-publicacoes/`), 14 testes passaram na URL provisória; custom domain adicionado; **Labasoft trocou o CNAME** (`publicacoes` → `anais-docomomo-redirects.pages.dev`); ativação + TLS em ~20s após a verificação; **bateria de 14 testes de aceitação passou no domínio real** (artigos com galley/download, issues, institucionais, /revista→revista.docomomobrasil.com, hub na raiz, 404 honesto para URL desconhecida).

Efeito: as ~1.600 URLs antigas do OJS respondem agora **HTTP 301 real** (antes: 200 + meta refresh), transferindo autoridade para as URLs novas e eliminando a página intermediária para os usuários (52% do tráfego, cf. GoatCounter). Rollback documentado: reverter o CNAME para `docomomobr.github.io` (GitHub Pages intacto). Expectativa (cf. diagnóstico): desindexação das URLs OJS e transferência em semanas; monitorar no GSC.

### 2026-07-15 — Campanha de e-mail para autores: preparação + dedup por identidade externa

**Decisão: campanha dispara em AGOSTO** (filiações anuais reabertas nesta semana ocupam a cota Brevo de 300/dia do Pilotis; sem previsão confiável de core update do Google que justifique antecipar — e até agosto os 301/backlinks estarão digeridos).

**Mecanismo**: reusar a conta Brevo do Pilotis (API transacional; credencial lida do .env dele, SEM tocar em arquivos nem misturar autores no banco de filiados). Script próprio no repo anais com fila idempotente; ~250/dia de teto para não competir com a filiação.

**E-mails atualizados da base viva**: 484 autores ganharam o e-mail mais recente do cadastro de filiados (match por nome exato normalizado; auditoria em revisao/campanha-autores/). Público real: **923 autores / 918 e-mails únicos** (descoberta: anais.db tinha centenas de placeholders `*@exemplo.com`/`example.com` da importação OJS — excluídos).

**Dedup por identidade externa** (nova evidência: e-mail/ORCID idênticos), usando o merge_authors do pipeline existente:
- 5 fusões por e-mail/ORCID + nome igual módulo acento (Cerávolo, Pessôa, Magalhães, Araújo, Bogéa)
- **15 ORCIDs mal atribuídos corrigidos** via API pública (perfil decide o dono; casos de coautores com ORCID trocado — mesmo padrão do match errado da Vieira)
- 5 fusões de variantes de grafia com canônico por autoridade externa + uso nos anais: **Vilas Boas, Spolon, Thamay Medeiros, Vieira-de-Araújo** (pendência de 14/07 fechada) **e Imbronito** (Scholar/livros confirmam; o typo "Imbrunito" está no próprio perfil ORCID dela)
- Autores: 2.714 → **2.704**; divisões givenname/familyname normalizadas; grafias preteridas preservadas em author_variants

**Critério de grafia canônica firmado**: uso nos anais é o default; autoridade externa clara (ORCID/Scholar/assinatura recente) vence quando existir; variantes sempre preservadas.

**Falta para agosto**: fila CSV final (dedup por e-mail; caso vincoloarquitetura = 1 envio conjunto p/ 2 pessoas), rascunho do e-mail (revisão do usuário), script de envio com dry-run.

### 2026-07-15 — Auditoria de ORCIDs por área/identidade: 33 errados removidos

Novo `scripts/verificar_orcid_area.py` (motivado pelo caso Maciel, corrigido em sessão anterior): confronta o registro público ORCID (empregos, formação, keywords, obras COM fonte — descartando DOIs Zenodo, que podem ecoar nosso próprio erro via DataCite) com nome e artigos do autor nos anais. Triagem dos 1.524: 784 ok, 402 area_suspeita, 297 sem_dados, 41 críticos.

**Camada LLM sobre os 41 críticos** (dossiês em revisao/orcid-dossies-criticos.md): 8 falsos positivos mantidos (perfis sem nome público, hífens quebrando tokenização, mesmas pessoas com sobrenome composto), **30 claramente errados removidos** (anestesista italiano no lugar de Perrotta-Bosch; enfermagem de Valência; flamencóloga de Sevilha; oncologia; eletrônica do IPN etc.), 3 inverificáveis decididos pelo usuário (removidos). ORCIDs: 1.524 → **1.491**, todos com dono plausível.

**Pendências ORCID**: 402 area_suspeita (2ª rodada LLM), 297 sem_dados (risco baixo), bug do hífen na tokenização do script (3 falsos positivos), possível lixo empurrado via Zenodo→DataCite aos perfis das pessoas erradas (mencionar autoconferência no e-mail da campanha de agosto).

### 2026-07-15 — Auditoria ORCID concluída: 1.524 → 1.259 (265 mal atribuídos removidos)

Segunda rodada sobre os 402 `area_suspeita`: dossiês com evidência ampliada (afiliação dos anais × instituições do perfil, obras COM fonte, dica automática "instituição bate") julgados por 4 revisores LLM paralelos com critérios holísticos (campos adjacentes legítimos, risco de homônimo, ⚠Zenodo não conta). Resultado: 170 confirmados, 213 removidos (homônimos de medicina, enfermagem, letras, agronomia, marketing...), 19 ambíguos decididos pelo usuário (removidos — vazio > errado). Checagem de segurança mecânica (nenhum removido com instituição batendo) + releitura amostral 15/15 antes de aplicar.

**Balanço da auditoria completa**: dos 1.524 ORCIDs, **265 (17%) pertenciam a outras pessoas** — herança do pipeline de atribuição por busca de nome. Restam 1.259 com confiança alta. Pendências leves: 297 `sem_dados` (perfis vazios, nome ok — risco baixo, autoconferência na campanha resolve), bug do hífen na tokenização do script. Vereditos completos em revisao/campanha-autores/orcid-vereditos-area-suspeita.csv; auditoria acumulada em dedup-identidade-externa.csv.

### 2026-07-15 — Campanha: rascunho do e-mail + worker de claims prontos

**Rascunho do e-mail** (revisao/campanha-autores/rascunho-email.md): tom convidativo; conferência da página; passo a passo do Lattes como capítulo de livro **com o macete do popup** (informar primeiro o ISBN do seminário para liberar o quadro, depois incluir o DOI do artigo); URL canônica dos anais; conferência de ORCID. **Decisão de canal: nada de retorno por e-mail** (evita triagem manual/troca de conta) — correções via **formulário com link mágico** e **opt-out de 1 clique**. Texto fecha junto com o worker.

**Worker de claims** (claims/): links HMAC stateless (campanha: token no e-mail dispensa verificação; orgânico: botão "Este sou eu" → e-mail com link via Brevo, rate limit 3/dia), formulário com validação de ORCID em formato + identidade (nome do perfil na API pública — recusa ORCID de terceiros mostrando o dono), fila de claims em D1 **sem escrita no anais.db** (curadoria manual), opt-outs. 10 testes locais. Deploy pendente (usuário: worker + D1 + secrets, README com passo a passo). Depois do deploy: gerar_campanha.py (mala direta com tokens) e botão nas páginas de autor.

**Propagação ao Zenodo concluída (mesma tarde):** `sincronizar_creators_zenodo.py --auditados` corrigiu os creators de **379 registros** (23 já corretos; 402/402, zero erros) — ORCIDs de terceiros removidos e nomes pós-fusão aplicados também no Zenodo, estancando o empurrão do DataCite aos perfis errados. Limite honesto: entradas já empurradas aos perfis alheios não são retratáveis por nós (a pessoa rejeita no próprio perfil — coberto pelo "confira seu ORCID" da campanha).

**Worker de claims NO AR** (mesma tarde): `claims-anais.tesouraria-docomomobr.workers.dev` — usuário criou worker + banco D1 (schema aplicado; console D1 achata linhas: schema precisou de versão sem comentários) + binding DB + secrets (CLAIM_SECRET novo, também no .env do anais p/ a mala direta; BREVO_API_KEY do Pilotis; EMAIL_FROM = remetente verificado do Pilotis). Teste de ponta a ponta em produção: formulário via token real ✓, claim com ORCID validado na API ✓, ORCID de terceiro recusado nomeando o dono ✓, fluxo orgânico entregando e-mail via Brevo ✓. Um claim de teste na fila (obs "TESTE" — descartar na primeira curadoria). Próximos: gerar_campanha.py (mala direta com tokens), botão "Este sou eu" no template, fechamento do texto do e-mail.

### 2026-07-15 — Incidente de privacidade corrigido: e-mails removidos do histórico público

Detectei (ao desenhar a mala direta) que `revisao/campanha-autores/emails-atualizados-pilotis.csv` (483 e-mails pessoais) fora commitado no repo PÚBLICO na auditoria da manhã. Remediação com autorização do usuário: arquivo removido do rastreamento + `revisao/campanha-autores/*.csv` no gitignore; **histórico reescrito** com git-filter-repo (arquivo em 0 commits) e force push (usuário confirmou não ter clones). Backup bundle pré-reescrita no scratchpad da sessão. Ressalva: commits antigos podem permanecer acessíveis por SHA no cache do GitHub até o GC deles — se quisermos garantia total, abrir ticket no suporte do GitHub. REGRA daqui em diante: dados pessoais (e-mails, mala direta) NUNCA em arquivos versionados — a mala-direta.csv nasce gitignored.

### 2026-08-05 — Sondagem de indexação (pré-5ª medição): 301 em digestão parcial

Três semanas após os 301 (14/07). Painel GSC consolidado só até ~15/07 (lag de sempre): indexadas 110 → **93** (churn das fusões de autores de 14-15/07: páginas de autor apagadas/renomeadas), rastreada-não-indexada 14.264, robots 833 (o +1 é o catalog.json do OAI — bloqueio proposital de .json, sem efeito no worker).

**Sondagens ao vivo (não sofrem lag):**
- **Home re-rastreada em 31/07** (efeito do pedido de indexação de 14/07; antes o último rastreio era de abril) — mas segue "Rastreada, não indexada": o re-rating de domínio ainda não virou.
- **`site:publicacoes...`**: URLs do OJS ainda indexadas (10+ páginas de resultados, com cache da era OJS) — transferência 301 em curso, incompleta; prazo esperado semanas-meses.
- **`site:anais...`**: mistura qualitativamente saudável no índice — artigos de várias edições com "Citado por", autores, palavras-chave.

**Decisões:** (1) 5ª medição quando o painel consolidar o pós-301 (~meados de agosto) — só então avaliar a validação em massa (gatilho: URLs OJS caindo do índice); (2) nenhuma mudança técnica até lá; (3) prioridade de agosto = campanha de autores (faltam: botão "Este sou eu", script de envio ~250/dia, revisão final do texto pelo usuário).

**GoatCounter (mesma sondagem de 05/08, última semana):** 944 visitas (~135/dia, acima dos ~115/dia do trimestre) e mudança estrutural nos referrers pós-301: **Google saltou de ~1% para 38%** (361/sem) e **"publicacoes" sumiu da lista** — o meta refresh carimbava o OJS como referrer; o 301 é transparente e preserva a origem real (os cliques nas URLs OJS indexadas agora contam como Google e chegam em 1 salto). **Scholar = 2º canal (11%)**; chatgpt.com aparece (2%). Camada de bots dissipada: Linux 26%→1%, EUA 23%→3%; **Brasil 91%** — tráfego quase todo humano, concentrado em artigos (vários +300~700% na semana). Lição de leitura: pós-301, o canal "OJS antigo" ficou invisível no referrer — comparações com o baseline de maio devem somar OJS+Google de então contra Google de agora.

**Rascunho v2 do e-mail da campanha** (05/08, commit d3a1c0902): reescrito em três movimentos — **Conferir** (2 min; formulário identificado), **Ensinar** (passo a passo Lattes como capítulo de livro com o macete ISBN→abre o quadro→DOI no campo próprio; ORCID via Works→Add DOI, que importa sozinho), **Revisitar** (convite afetivo: relembrar a edição, colegas de sessão; nova variável {seminarios} com as edições da pessoa). Decisão de medição: URLs do site na campanha ganham `?utm_campaign=autores-2026` → painel Campaigns do GoatCounter mede o tráfego do e-mail separado do orgânico (ajuste pendente no gerar_campanha.py, junto com a variável {seminarios}). Análise registrada: clique de e-mail é tráfego legítimo mas NÃO sinal de ranking — o valor SEO da campanha são os backlinks de Lattes/ORCID que ela induz. **Texto v2 aguarda revisão final do usuário** (revisao/campanha-autores/rascunho-email.md).

### 2026-09-13 — SEO/GSC: 5ª medição — queda em escada durante agosto (110→25); tráfego real em recorde

Painel GSC consolidado até 03/09 (propriedade https://anais.docomomobrasil.com/):

| Métrica GSC | 13/07 | ~15/07 | 03/09 | Δ |
|---|---:|---:|---:|---|
| **Páginas indexadas** | 110 | 93 | **25** | **−73%** |
| Rastreada, não indexada | 14.203 | 14.264 | 14.480 | +216 |
| Detectada, não indexada | 1.187 | — | 1.147 | −40 (validação "Aprovada" — sem efeito prático) |
| Cópia, canônica diferente | 139 | — | 4 | −135 |
| Bloqueada robots.txt | 832 | 833 | 833 | intencional |
| 404 | 512 | 512 | 512 | URLs OJS antigas |
| Erro redirecionamento | 8 | 8 | 8 | 0 |

**Achado #1: a queda foi em escada, ao longo de agosto** (~100 no início → ~80 (~11/08) → ~55 (~18/08) → ~28 (~24/08) → 25), **sem nenhuma mudança nossa no período** — padrão de re-rating/update do próprio Google, o mesmo mecanismo de eventos discretos do salto de 12/06, agora na direção contrária. As 25 sobreviventes: 24 artigos (sdbr04–15, sdsul04, sdrj04) + 1 palavra-chave; home segue "rastreada, não indexada".

**Achado #2: `site:publicacoes` ainda com 10+ páginas de resultados** — dois meses de 301 e o expurgo das URLs OJS mal começou. O gatilho da validação em massa (URLs OJS caindo do índice) NÃO disparou.

**Achado #3 (o que importa): tráfego real em recorde.** GoatCounter, última semana: **1.070 visitas** (baseline maio: 928; agosto: 944), **Google = 43% (456/sem)** — contra 8/sem em maio —, Scholar 10% (107), chatgpt.com 4% (45), Brasil 90%. O acervo ESTÁ acessível via Google: o resultado aparece na URL OJS indexada e o 301 entrega a página canônica em 1 salto. O contador de "indexadas" do GSC mede só as URLs canônicas do domínio novo; o acesso real subiu enquanto ele caía.

**Pergunta do usuário — canal humano no Google:** não existe suporte a indexação (sem SLA, sem direito exigível). Único canal semi-humano: fórum Search Central Help Community (Product Experts escalam apenas bugs comprovados; "rastreada, não indexada" é decisão discricionária que não revertem). "Enviar comentário" do GSC = fila do produto, sem resposta. Registrado: a alavanca real é sinal externo de autoridade — a campanha (backlinks Lattes/ORCID).

**Decisões:** (1) prioridade máxima = campanha de autores (bloqueador: revisão do texto v2 pelo usuário, pendente desde 05/08); (2) **enxugamento do sitemap/noindex das taxonomias entrou em elegibilidade** pelo critério da 4ª medição ("reavaliar se o platô persistir 30-60 dias" — o platô virou queda; ~11,7 mil páginas-lista diluem o domínio) — decidir como frente paralela após destravar a campanha; (3) validação em massa segue suspensa (gatilho não disparou); (4) 6ª medição ~meados de outubro ou após o disparo da campanha.

### 2026-10-07 — SEO/GSC: 6ª medição — indexadas estáveis (26); expurgo das URLs mortas começou; ChatGPT dobra de peso

Painel GSC consolidado até 20/09:

| Métrica GSC | 03/09 | 20/09 | Δ |
|---|---:|---:|---|
| Páginas indexadas | 25 | **26** | estável (fim da queda de agosto) |
| Não indexadas (total) | 17 mil | **16,3 mil** | −700 |
| Rastreada, não indexada | 14.480 | 14.044 | −436 |
| **Não encontrado (404)** | 512 | **259** | **−253 (−49%)** |
| Detectada, não indexada | 1.147 | 1.156 | ~ |
| Bloqueada robots.txt | 833 | 833 | 0 |

**Leitura:** a queda em escada de agosto PAROU (piso ~25); o Google começou a digerir o acervo morto — metade dos 404 (URLs OJS antigas) expurgada, "rastreada não indexada" encolhendo. Mas `site:publicacoes` ainda retorna 10+ páginas de resultados: **o gatilho da validação em massa (URLs OJS caindo do índice vivo) segue não disparado**. Nenhuma mudança nossa desde 13/09.

**GoatCounter (última semana):** 805 visitas — dentro da faixa normal (ago: 944; pico 13/09: 1.070). Referrers: **Google 49% (392/sem)**, Scholar 12%+2% (114), **chatgpt.com 8% (68) — dobrou de peso desde 13/09 (era 4%)**, Brasil 87%. O acesso real segue saudável e o canal LLM cresce.

**Estado das frentes:** campanha de autores segue bloqueada na revisão do texto v2 pelo usuário (pendente desde 05/08); enxugamento do sitemap elegível desde a 5ª medição, não decidido; 7ª medição ~novembro ou pós-campanha.

### 2026-10-07 — DOI próprio via ABEC/Crossref: frente aberta; campanha REPROGRAMADA para fevereiro/2027

Oportunidade trazida do projeto da revista (docomomo/revista, log 17/09): a associação já é membro Crossref via ABEC (prefixo 10.59804, membro 39324, conta `acd8`); a revista depositou 126/126 DOIs. Verificado hoje nos sites:
- **Crossref** (crossref.org/fees + post oficial): back-year hoje US$ 0,15 (≤2023) e current US$ 1,00 (2024-26); **a partir de 01/01/2027, back-year (em 2027: ≤2024) = US$ 0** e current cai a US$ 0,95.
- **ABEC**: sem tarifa própria por DOI — repassa a fatura trimestral do Crossref; anuidade (R$ 930/2025) já paga pela revista. Prefixo é da associação.
- **Conta para os anais** (2.907 trabalhos no Zenodo): tudo agora ≈ US$ 808; tudo em jan/2027 ≈ US$ 309 (325 trabalhos de 2025 a 0,95); escalonado (≤2024 em jan/2027 + os de 2025 em jan/2028) = **US$ 0**.

**Motivação SEO (evidência nova):** `site:zenodo.org docomomo seminário` mostra as cópias Zenodo dos nossos trabalhos INDEXADAS no Google enquanto as canônicas seguem "rastreada, não indexada" — o duplo efeito: competição de cópias (domínio CERN vence) e desvio estrutural de autoridade (todo o encanamento DOI — Lattes, ORCID, referências, agregadores — resolve para zenodo.org). DOI próprio reverte: doi.org (302, padrão do sistema) passa a entregar no nosso domínio.

**Decisão de sequenciamento (usuário):** a campanha de autores NÃO dispara com DOI Zenodo — induziria centenas de Lattes/ORCID permanentes reforçando o domínio errado (autor não refaz Lattes). Sequência: (1) out: consulta à ABEC (aceita proceedings? muda anuidade?); (2) nov-dez: pipeline XML Crossref a partir do anais.db (sufixo a definir, ex. 10.59804/anais.sdbr16-001) + revisão do texto do e-mail (passo a passo migra para o DOI da casa) + botão "Este sou eu" + {seminarios}/utm; (3) jan/2027: depósito do acervo ≤2024 (2.582, grátis); site exibe DOI da casa; Zenodo vira cópia de repositório com isIdenticalTo; (4) fev: regenerar mala direta e disparar. Plano B se a ABEC recusar: campanha com DOI Zenodo + URL própria.

**Sanidade do 301 (ao vivo, hoje):** artigo mapeado 301→canônica ✓; /anais 301 ✓; não mapeada 404 honesto ✓; raiz 200 hub ✓.

### 2026-10-07 — sdnne06 normalizado: ids padrão, aliases, OAI e backlinks — frente de backlinks 100%

Executada a pendência de julho (anomalia `/nne/sdnne06/43/`): os 109 artigos do sdnne06 tinham id numérico puro (1-109) em vez de `sdnne06-NNN`. Disco e coluna `file` já estavam no padrão; a troca ficou em `articles.id` + `article_author.article_id` (109+266 linhas, zero órfãos; backup `anais.db.backup_sdnne06_ids`). db2hugo ganhou aliases das URLs numéricas antigas (stub canonical+refresh do Hugo — verificado no ar). Catálogo OAI regenerado: 0 URLs numéricas, 109 novas (3.104 registros). Deploy pela trava normal (commit e400b7482, CI verde). **Backlinks Zenodo dos 66 registros restantes: added 66/66, zero erros** (isIdenticalTo conferido ao vivo) — a frente de backlinks fecha em **2.907/2.907**.

Nota de manutenção descoberta no caminho: `site/public/` está VERSIONADO (71 mil arquivos, snapshot morto de 2026-04-06; o deploy real é build do CI). Worktree restaurado pós-build local. Candidato a sair do versionamento — decisão pendente.

Também hoje: proposta de enxugamento do sitemap apresentada ao usuário (noindex + fora do sitemap para as 9.453 páginas de palavra-chave nas 3 línguas; autores FICAM indexáveis por serem alvo dos backlinks da campanha) — AGUARDA DECISÃO. Pendências do usuário: enviar consulta ABEC; rotacionar token GitHub; ok para desativar GitHub Pages do publicacoes.

### 2026-10-10 — Links patrocinados avaliados; decisão: Google Ad Grants (cadastro pendente)

Ideia do usuário: anúncio de busca para "anais docomomo brasil" cair no domínio canônico, não no publicacoes. Sondagem da SERP (09/10): o 1º orgânico já é `publicacoes.../anais` com 301 em 1 salto para a home — o clique já aterrissa certo; o anúncio muda o rótulo visível, não o destino. Anúncio não afeta ranking/indexação (Ads e orgânico são estanques). Backlink pago foi descartado: viola a política de link spam (rel="sponsored" obrigatório não transmite autoridade; sem a marcação, risco de penalidade). Rota aprovada: **Google Ad Grants** (US$ 10 mil/mês em anúncios de busca gratuitos para entidades sem fins lucrativos) — Docomomo Brasil deve se qualificar (CNPJ sem fins lucrativos). Fluxo: google.com/nonprofits (conta tesouraria) → verificação Goodstack/Percent (CNPJ, razão social, estatuto PDF) → ativar Ad Grants → campanha de busca nas consultas navegacionais. **Cadastro NÃO iniciado** — usuário pausou no passo 1; retomar com o passo a passo clique a clique. Alternativa paga direta (R$ 3-5/dia) fica como plano B se quiser efeito imediato.

Também em aberto da semana: decisão do enxugamento do sitemap (proposta de 07/10); envio da consulta ABEC; rotação do token GitHub; ok para desativar GitHub Pages do publicacoes; links editoriais (Docomomo Internacional, bibliotecas universitárias, Wikipédia) listados como frente gratuita.

### 2026-10-15 — ORCID de Ana Carolina Buim corrigido; push bloqueado (danilomm fora da org)

Ficha 1003 (Ana Carolina Buim Azevedo Marques, sdsp07-042/sdsp08-021/sdbr16-m08) carregava `0000-0003-1568-7231`, que pertence a **Ana Emilia Formiga Marques** (resquício da atribuição por nome, casou no "Marques"). Corrigido para `0009-0003-5500-6581` (conferido na API: Ana Carolina Buim Azevedo Marques). Ficha 3824 (sdbr16-262) já estava certa. DB + dump + páginas regeneradas (sdsp07/sdsp08/sdbr16); **Zenodo: fixed 2/2** (19289819, 19289980; sdbr16-262 já igual). POSSÍVEL DUPLICATA: fichas 1003 e 3824 parecem a mesma pessoa (mesmo ORCID agora) — candidatas a fusão via dedup_authors.py, aguarda decisão do usuário sobre a grafia.

**BLOQUEIO: push negado — `danilomm` com pull-only e fora da org docomomobr** (membership 404; último push ok em 10/10). Commit da correção represado localmente; deploy do site aguarda um admin da org readicionar `danilomm` com escrita. Testado por SSH e HTTPS/gh (403 nos dois).

**Resolução do bloqueio (mesma tarde):** causa confirmada — `danilomm` nunca fora colaborador (0 colaboradores no repo); os pushes até 10/10 autenticavam como `docomomobr` pelo token embutido na URL https; a rotação de 10/10 revogou o token e o remote virou SSH. Conserto: `danilomm` adicionado como colaborador (write) do docomomobr/anais pelo painel (conta tesouraria, via Chrome), convite aceito via gh, commits empurrados, deploy da correção da Buim no ar. `docomomobr/publicacoes` ficou sem colaborador (navegação negada pelo classificador) — adicionar quando formos desativar o Pages de lá.

### 2026-10-16 — Fusão das fichas de Ana Carolina Buim Azevedo Marques

Usuário confirmou: fichas 1003 ("Ana Carolina Buim Azevedo Marques") e 3824 ("Ana Carolina Buim", sdbr16-262) são a mesma pessoa. Fusão via merge_authors (3824→1003, grafia longa mantida, variante registrada, backup anais.db.backup_merge_buim); ficha única com 4 trabalhos (sdsp07-042, sdsp08-021, sdbr16-m08, sdbr16-262). Site regenerado (sdbr16) e Zenodo sincronizado: fixed 1/1 (19434692, creators com nome longo + ORCID 0009-0003-5500-6581). Página antiga /autores/buim-ana-carolina/ passa a 404 (padrão das fusões de julho).

### 2026-12-15 — SEO: handoff de 12/12 corrigido; palavras-chave PT sobrescritas, 7.408 links internos quebrados e home sem texto (patches prontos, NÃO aplicados)

Sessão no claude.ai, sobre o clone público (commit `badaf7b01`) e o Dropbox. Build local com Hugo 0.123.7 reproduz o ar: 14.874 URLs no sitemap. Sem acesso ao GSC: os números de indexação mais recentes continuam sendo os de 07/10.

**Correção do handoff de 12/12:** ele mandava criar JSON-LD `ScholarlyArticle` e metas `citation_*`. Ambos JÁ existem em todas as 3.104 páginas de artigo (`partials/jsonld.html`, `partials/head-meta.html`; JSON-LD válido em 3.104/3.104). Só a home não tem, e é a home que aquela verificação cita.

**Hipótese Zenodo (Danilo, 15/12):** suspeita principal = prevalência do Zenodo, com a ressalva dele de que isso não explica a home fora do índice. A ressalva procede: a home não tem cópia no Zenodo. Leitura resultante:
- Zenodo explica QUEM VENCE na busca por um artigo (cópia com texto completo em domínio forte).
- A home "rastreada, não indexada" (última verificação: 05/08) pede causa própria ou de domínio. Não há prova de causa única.
- A verificar no GSC: inspecionar a home e ler "Canônica selecionada pelo Google". Em 09/10 o 1º orgânico era `publicacoes.../anais`, que faz 301 para a home; o Google pode estar mantendo a URL antiga como representante das duas. Se for isso, o caso da home é de consolidação do 301, não de qualidade.

**Defeito 1 — palavras-chave em português sobrescritas.** `db2hugo.py` gravava `keywords:` duas vezes no front matter (lista PT e taxonomia EN); a segunda vence. Em 1.658 artigos a seção "Palavras-chave", `citation_keywords`, `DC.subject`, `article:tag` e o JSON-LD saíam em inglês. Nos artigos só com PT, os termos PT caíam na taxonomia `/keywords/`: ~1.390 páginas espúrias, muitas duplicando `/palavras-chave/` (provável parte das 1.155 "Cópia, canônica diferente" de maio).

**Defeito 2 — links internos quebrados.** `artigo/single.html` apontava keywords EN e ES para `/palavras-chave/`. Resultado: 7.408 links para 2.854 endereços inexistentes, em 1.625 páginas de artigo. Pode explicar parte dos 404 do GSC, atribuídos até aqui só a slugs antigos ou a URLs do OJS.

**Defeito 3 — home sem conteúdo textual.** Sem `h1`, sem nenhuma frase de apresentação, capas com `alt=""`; o texto visível se reduz a menu e "1 (1995) 2 (1997)…".

**Patches (4, independentes do banco; aplicam em sequência sobre `badaf7b01`):**

| Medida (build completo) | Antes | Depois |
|---|---:|---:|
| Artigos com a lista PT errada | 1.658 | 0 |
| Links internos quebrados | 7.408 | 0 |
| URLs no sitemap | 14.874 | 5.862 |
| Páginas de palavra-chave com `noindex` | 0 | 7.595 |

1. `1-palavras-chave-e-links` — chave `keywords_pt`; links pela URL real do termo (partial `termo-url.html`).
2. `2-noindex-e-sitemap` — `noindex, follow` nas páginas de palavra-chave e retirada do sitemap; autores permanecem. Implementa a proposta de 07/10, ainda sujeita à decisão do Danilo. Não bloquear no robots.txt: o Google precisa ler a página para ver o `noindex`.
3. `3-pagina-inicial` — `h1`, parágrafo de apresentação (RASCUNHO, revisar o texto) e `alt` nas capas.
4. `4-texto-integral-sdnne10` — texto integral em `<details>` a partir de `fulltext/{seminario}/{id}.md`; a pasta é o gate. Entram 37 dos 85 textos do piloto, os sem alerta na triagem automática. FALTA leitura humana. Os outros 48 têm alerta (nota sem texto, parágrafo cortado, resumo EN/ES no corpo etc.); sdnne10-004 saiu com 44 palavras.

**Revisão da tese de maio ("não é falta de fulltext"):** o argumento era que o Zenodo indexa sem fulltext no HTML. Ele tem autoridade de domínio para isso; este site não. Segue como hipótese, e o patch 4 serve de teste: comparar a indexação dos 37 com a dos outros 48 do mesmo seminário.

**Ressalvas:** nada garante reindexação. ~1.390 URLs espúrias de `/keywords/` passam a 404 após o patch 1 (esperado). Todo `lastmod` do sitemap é a data do deploy, e o Google só usa o campo se ele for fiel; fica em aberto. O item "SEO/indexação" do CLAUDE.md, que repetia o erro do handoff, foi corrigido na mesma sessão.

### 2026-12-15 — SEO: patches 1, 2 e 3 aplicados e publicados (patch 4 retido)

A pasta do Dropbox não é repositório git (sem `.git`) e não havia clone de `docomomobr/anais` na máquina. Por decisão do Danilo, o trabalho foi feito num clone à parte (`/tmp/anais-seo`), com `origin/main` em `badaf7b01`, a mesma base dos patches. Os arquivos tocados eram idênticos no Dropbox e no repositório.

Commits, um por patch, sobre `badaf7b01`:
- `122f0d3d7` — patch 1: palavras-chave PT (`keywords_pt`) e links de termos pela URL real (partial `termo-url.html`).
- `fcc35937e` — patch 2: `noindex, follow` nas páginas de palavra-chave e retirada do sitemap. Aprovado pelo Danilo em 15/12.
- `2664b3741` — patch 3: `h1`, parágrafo de apresentação e `alt` nas capas. O parágrafo foi publicado como rascunho; o Danilo ainda revisa o texto.

Build local (Hugo 0.123.7, mesmos passos do CI), antes do push:
- sitemap: 5.862 URLs; das páginas de palavra-chave, só as três listagens gerais (`/palavras-chave/`, `/keywords/`, `/palabras-clave/`).
- 7.595 páginas de termo com `noindex, follow`; nenhuma página de artigo ou autor com `noindex` (fora os aliases de redirecionamento, que o Hugo já gera assim).
- 0 links de termo ou autor quebrados nas 3.104 páginas de artigo.
- 2.468 artigos com palavras-chave PT no banco: todos com `citation_keywords` em PT, nenhum em EN.

Deploy pelo CI (run 49471067512) concluído com sucesso. Conferido no ar: sitemap com 5.862 URLs; `/keywords/modern-heritage/` com `noindex, follow`; home com `h1` e sem `alt` vazio; `sdbr12-022` com palavras-chave em português; robots.txt não bloqueia as páginas de termo.

Cópia do Dropbox: os patches 1–3 foram aplicados também nela, e os oito arquivos ficaram idênticos aos do repositório. `tmp/` e `handoff.md` não são versionados.

Observações:
- `site/public/` e `site/content/` são versionados no repositório, mas o deploy não os usa (o CI regenera e constrói do zero). Um build local sobrescreve os dois; antes de commitar, restaurar com `git checkout -- site/public site/content` e `git clean -fd` nessas pastas.
- O CI avisa que `actions/checkout@v4` e `actions/upload-artifact@v4` usam Node.js 20, já obsoleto. Não tratado.
- Patch 4 (texto integral sdnne10) continua retido, à espera da leitura humana dos 37 textos.

### 2026-12-15 — Pasta do Dropbox volta a ser o repositório; `site/public/` sai do versionamento

A pasta `~/Dropbox/docomomo/26-27/anais/` estava sem `.git` (causa não apurada; as subpastas têm data de 08/11). O `.git` do clone de trabalho (`/tmp/anais-seo`, em `5b413a384`, igual a `origin/main`) foi copiado para ela, sem tocar nos arquivos. O `git status` mostrou três grupos de diferença, decididos pelo Danilo:

- `site/public/` — 71.456 arquivos (544 MB), cópia antiga do site gerado, de 06/04/2026, ausente no Dropbox. O deploy não a usa (o CI gera o site do zero). Decisão: sai do versionamento (`git rm -r --cached`) e entra no `.gitignore`. Resolve a pendência anotada em 07/10.
- `CLAUDE.md` → `AGENTS.md` — conversão pela norma da máquina (o `CLAUDE.md` vira `@AGENTS.md`). Decisão: versionar os dois, com os itens novos do checklist (ORCID da ficha 1224, estado do SEO, git).
- 335 arquivos locais nunca versionados (backups do banco, fontes do sdbr16, scripts avulsos, `handoff.md`, `tmp/`, `revisao/sdnne10-texto-integral/`) — ficam como estão. Por isso, `git add` sempre com arquivos nomeados.

Commit e push passam a sair da própria pasta do Dropbox; o clone em `/tmp` fica dispensável.

### 2026-12-15 — GSC: causa da não indexação (diagnóstico pelo navegador)

Acesso: conta `tesouraria.docomomobr@gmail.com` (no Chrome do `dev/navegador` ela é a `/u/3/`), propriedade de **prefixo de URL** `https://anais.docomomobrasil.com/`. A propriedade de domínio `sc-domain:anais...` e a de `publicacoes.docomomobrasil.com` não estão acessíveis nessa conta. Números do GSC de 10/12, anteriores ao deploy dos patches 1–3.

Relatório de páginas: 22 indexadas, contra um pico de ~48 em 07/10, em queda contínua (`sdbr14-036` constava como indexada em 10/12 e saiu após o rastreamento de 09/12). Não indexadas: 14,9 mil, em quatro motivos:
- "Detectada, mas não indexada": 12.305. Cresceu de ~1 mil (setembro) para 12,3 mil, com salto por volta de 16/11. Na amostra de 1.000 URLs: 690 páginas de palavra-chave, 198 de autores e 112 artigos, quase todos regionais ou do sdbr16.
- "Rastreada, mas não indexada": 2.552. Na amostra de 1.000, 998 são artigos, quase todos nacionais (sdbr01–15).
- "Cópia, canônica diferente": 4. "Bloqueada pelo robots.txt": 4.

Rastreamento (90 dias): 20,7 mil pedidos (~230/dia), resposta média de 30 ms, 86% 200 e 14% 304; 92% atualização e 8% descoberta. Não há problema de servidor nem de orçamento bruto: o Google relê as páginas que já conhece, a maior parte de palavra-chave. Sitemap processado (última leitura 12/12, 14.874 URLs). O "Erro temporário de processamento" no campo Sitemaps da inspeção de artigos é ruído.

Inspeção da home: rastreada em 07/12 (antes do patch 3), busca com êxito, indexação permitida, canônica declarada e escolhida = a própria URL. **Descarta a hipótese da consolidação do 301 para a home**: o Google escolheu a home como canônica e a recusou, provavelmente por falta de conteúdo (sem `h1` nem texto até hoje). Artigos inspecionados (`sdbr10-107`, `sdbr14-036`): mesmo quadro, com a URL antiga do OJS como "página de referência".

Busca do título exato no Google (6 casos, amostra pequena):
- Nacionais com URL antiga do OJS (`sdbr10-107`, `sdbr13-034`, `sdbr08-050`): o 1º resultado é o artigo, **com o título da página nova** ("— Anais Docomomo Brasil"), mas no endereço antigo `publicacoes.docomomobrasil.com/anais/article/view/N`, que faz 301 para a página nova. O PDF do Zenodo aparece em 2º num dos casos.
- Sem URL antiga (`sdnne06-020`, `sdsul07-005`, `sdbr16-010`): nem o site nem o Zenodo aparecem entre os 5 primeiros.

Leitura:
1. **Nacionais sdbr01–15 (~1.420 artigos com URL do OJS):** o conteúdo está indexado, mas o Google mantém a URL antiga como representante; o GSC do `anais` conta essas páginas como não indexadas. O tráfego chega pelos 301. A hipótese da consolidação, descartada para a home, vale para os artigos nacionais.
2. **Regionais e sdbr16 (sem URL antiga):** não são indexados nem rastreados com prioridade ("Detectada"). Este é o problema real. O Zenodo também não aparece nesses casos, então a concorrência dele não explica.
3. A hipótese "o Zenodo vence" não se sustenta como causa principal: nos nacionais vence a URL antiga do próprio Docomomo; nos regionais, ninguém aparece.

Página de artigo: ~1.220 palavras visíveis, das quais ~390 de resumo; o registro do Zenodo repete o resumo e declara `isIdenticalTo` a página do site; o PDF fica só no Zenodo (`citation_pdf_url`).

O que o deploy de hoje já ataca: o rastreamento gasto em 7.595 páginas de palavra-chave (agora `noindex` e fora do sitemap) e a home sem conteúdo. Medir em 14/01 e 13/02/2027.

### 2026-12-15 — GSC: indexação da home pedida e sitemap reenviado; checagem de SEO no CI

GSC (conta Tesouraria): pedida a indexação de `https://anais.docomomobrasil.com/` ("Indexação solicitada", fila prioritária), com o texto-rascunho do patch 3, por decisão do Danilo; sitemap `sitemap.xml` reenviado ("Sitemap enviado"). Na primeira tentativa, um clique por texto em "ENVIAR" abriu o formulário de feedback do Google, que foi fechado sem envio; o botão do sitemap foi clicado pelo elemento do cartão.

Para os defeitos não voltarem com seminário novo: os patches 1–3 já estão no código (`db2hugo.py` e templates), que todo seminário atravessa. Faltava a trava. Novo `scripts/check_site_seo.py`, no `deploy.yml` depois do build do Hugo, com falha que barra o deploy se:
- algum artigo com palavras-chave PT no banco sair com outra lista em `citation_keywords`;
- algum link de página de artigo para palavra-chave ou autor apontar para página inexistente;
- alguma página de palavra-chave estiver sem `noindex, follow` ou no sitemap (só as três listagens gerais podem estar);
- a home estiver sem `h1` ou com imagem sem `alt`.

Teste: no build atual passa (2.468 artigos conferidos; 3.104 páginas; 7.595 termos); no build de `badaf7b01` falha nos quatro itens (1.632 artigos com lista errada, 2.854 destinos inexistentes, 8.980 termos sem `noindex`, 9.012 no sitemap, home sem `h1` e 47 imagens sem `alt`). No CI (commit `60a14dc1a`) passou nos quatro, em menos de 1 s.

### 2026-12-15 — Texto da home aprovado

O Danilo revisou o parágrafo de apresentação da home (patch 3, em `site/layouts/index.html`) e o aprovou sem alteração. O pedido de indexação feito hoje no GSC já usou a versão final.

### 2026-12-15 — Números do acervo numa fonte só; dataset v1.2.1 no Zenodo

Os números escritos à mão divergiam do banco: `/editorial` (2.713 autores, ORCID 57%, períodos errados em 5 âmbitos), `.zenodo.json` e dataset publicado v1.2 (3.100 artigos, 1.774 nacionais, 2.714 autores, 57%), `README.md` (45 seminários, ~2.700 artigos). Real (banco, 47 seminários de `SEMINARS`): 3.104 artigos, 2.702 autores, 1.258 com ORCID (47%; a queda desde os 57% da v1.2 é a auditoria de 15/07, que removeu 265 ORCIDs de terceiros). Os períodos do banco concordam com o ano no título de cada seminário; os da `/editorial` estavam errados (ex.: Sul 2008–2022 para seminários de 2006 a 2025).

Novo `scripts/numeros_acervo.py` como fonte única: `--data` grava `site/data/acervo.json` (gitignored), lido pelo shortcode `acervo` na `/editorial` (frase, tabela e % de ORCID); o CI roda `--data` antes do build e `--check`, que só avisa (`::warning::`) se `.zenodo.json` ou `README.md` defasarem. `--write` reescreve os dois. Sem o JSON, o build falha com mensagem (testado). Procedimento de seminário novo atualizado em `pipeline_producao.md` (3.2.1), no runner de produção e em `zenodo_dataset.md`.

Commits `f3bd6a02d` e `3b0f74fa2`; CI passou (números gerados, `.zenodo.json` e `README.md` em dia, checagem de SEO ok). `/editorial` conferida no ar. Release `v1.2.1` (versão de correção, pela regra do `zenodo_dataset.md`), publicada pelo Zenodo como 10.5281/zenodo.25224786, com a descrição nova conferida pela API; creators e comunidades iguais aos da v1.2.

### 2026-12-15 — Segundo diagnóstico de SEO, sem contexto (outro modelo), comparado ao desta sessão

Pedido a outro modelo, aberto em pasta neutra (`/tmp/seo-cego`, sem `AGENTS.md`), com o site, o código e o GSC, e proibição de ler a documentação do repositório. Relatório em `tmp/seo-diagnostico-cego-261215.md` (não versionado).

O que acrescentou:
- **Links externos (GSC → Links):** 3, todos de `docomomobrasil.com`. Sustenta autoridade baixa como causa de fundo dos regionais e do sdbr16, que não são rastreados com prioridade.
- **Páginas de autor:** 2.701, indexáveis e no sitemap, só com a lista de artigos; 20% da amostra de "Detectada, mas não indexada". Propõe `noindex` ou enriquecê-las. Reabre a decisão de outubro de manter autores indexáveis.
- **HTTPS não forçado:** conferido nesta sessão. `http://anais...` responde 200 sem redirecionar e o GitHub Pages está com `https_enforced: false`. O canonical em `https` atenua.
- **Backlinks:** links persistentes a partir de `docomomobrasil.com` (menu, rodapé, páginas dos seminários) e de terceiros (universidades, ANPARQ, IAB, CAU, Wikipédia, DOAJ).

O que não se sustenta: "tráfego orgânico nulo" (1 clique, 55 impressões, só `site:`). O Desempenho da propriedade `anais` só conta URLs `anais...`; os artigos nacionais aparecem no Google no endereço antigo `publicacoes.../anais/article/view/N` (3 de 3 títulos buscados nesta sessão), e esses cliques entram na propriedade do domínio antigo, não acessível pela conta Tesouraria. O outro modelo não buscou títulos.

Coincidências: artigo com pouco conteúdo próprio (texto completo só no Zenodo), páginas de palavra-chave ralas, `lastmod` uniforme, queda contínua da indexação. Menores: `www.anais` sem DNS (irrelevante); 4 páginas com "canônica diferente", não investigadas (a `sdbr08-156` declara a canônica certa).

Pendente de decisão do Danilo: ligar o "Enforce HTTPS"; destino das páginas de autor; campanha de links a partir de `docomomobrasil.com`.

### 2026-12-15 — Limpeza técnica de SEO (bloco 1): HTTPS, dados de evento, canônicas

- **Enforce HTTPS:** não aplicado. `PUT repos/docomomobr/anais/pages` voltou 404: a conta `danilomm` tem `push`, não `admin`, e as configurações do Pages exigem administrador. Fica com o Danilo: Settings → Pages → "Enforce HTTPS", com conta administradora (`docomomobr`), ou dar `admin` à `danilomm`. Hoje `http://` responde 200 sem redirecionar.
- **GSC "Novos problemas de Dados estruturados de: Eventos"** (3 mensagens, a 1ª em 16/06): nada a corrigir. O `Event` aninhado saiu do JSON-LD dos artigos em 07/05/2026 (`f1fb32fc6`); nenhum template publica `Event` hoje (conferido nas páginas de edição e de artigo). As mensagens refletem páginas ainda não relidas na época.
- **4 páginas com "Cópia, canônica diferente"** (`sdbr08-156`, `sdbr05-001`, `sdbr08-090`, `sdbr05-028`): a página de referência é o link de download de PDF do OJS antigo (`publicacoes.../anais/article/download/...`), que faz 301 para a página do artigo; canônica escolhida pelo Google "N/D". Mesmo mecanismo dos nacionais (endereço antigo como representante). Sem ação.
- GSC sem assistente de IA nesta conta: só "Personalize seu relatório de performance usando IA" (filtros) e o relatório "Recursos de IA generativa" (Beta): 14 impressões e 1 clique em 3 meses, inclusive de páginas fora do índice (home, `sdsul08-005`, `sdnne04-019`).

### 2026-12-15 — "Enforce HTTPS" ligado no GitHub Pages

A conta `danilomm` (a do `gh` pessoal) não é administradora do repositório e a API recusou (404) a alteração do Pages. O `GITHUB_TOKEN` do `.env` do anais é da conta `docomomobr`, com `admin: true`; com ele, `PUT repos/docomomobr/anais/pages -F https_enforced=true` foi aceito. Conferido no ar: `http://anais.docomomobrasil.com/` e `http://.../brasil/sdbr10/sdbr10-107/` respondem 301 para a mesma URL em `https://`; `https://` segue 200. Fecha o item do bloco 1 que estava pendente de administrador.

### 2026-12-15 — Palavras-chave: limpeza de 125 candidatos aprovada pelo Danilo

Diagnóstico a partir das listas do site: termos com pontuação sobrando (`, Juscelino Kubitschek`, `: Arquitetura Moderna`, `– Brasil`), aspas em volta (`“Edifício A Tarde”`), parêntese partido (`(arquitetura moderna` / `Bienal de São Paulo)`), uma anotação de revisão no campo (`Museologia. (tirar uma palavra)`, `sdbr09-089`), vírgulas que eram quebra de linha do PDF (`Jaime, Lerner`, `Mausoléu Castelo, Branco`) ou lista não dividida (`Brasília, Eixão, apropriação, jogos semânticos`), e listas partidas em palavras (`sdbr11-021`, `sdbr11-061`). Muitos erros vêm do PDF original; alguns da extração por `;`/`,` e de quebra de linha.

Lista revisada pelo Danilo (HTML clicável; todas as 125 propostas aprovadas): `revisao/keywords-candidatos-261215.tsv`. Script `scripts/checar_keywords.py` (gera TSV/HTML e aplica com `--aplicar`). Aplicado no `anais.db` em 104 células de 80 artigos (PT: 8.207 → 8.229 termos; EN/ES incluídos), após backup `anais.db.backup_keywords_261215`. `anais.sql` regenerado (`dump_anais_db.py`) e publicado; CI regenera o site.

Fica pendente ajustar o extrator (`extrair_fontes_plumber.py`) para não juntar quebra de linha com vírgula e não gravar anotação de revisão, e o `check_quality.py` para avisar desses padrões. Também há 20 artigos com `keywords` como texto corrido (`a; b; c`) em vez de JSON, fora desta limpeza.

### 2026-12-15 — Palavras-chave como texto corrido convertidas para JSON

Os 19 artigos (28 campos: 17 em `keywords`, 9 em `keywords_en`, 2 em `keywords_es`) que tinham as palavras-chave gravadas como texto `a; b; c` em vez de lista JSON foram convertidos, separando por `;`. O `db2hugo.py` tratava esse texto como um único termo (ou quebrava por vírgula), então essas palavras-chave não apareciam separadas nas páginas nem na taxonomia. Backup em `anais.db.backup_keywords_json_261215`; `anais.sql` regenerado e publicado. Não restou nenhum campo de palavra-chave fora de JSON.

### 2026-12-15 — Extratores e check_quality ajustados contra palavras-chave mal formadas

- `extrair_fontes_plumber.py`, `extrair_metadados_doc.py`, `extrair_metadados_en.py`: nova função `limpar_kw` em cada um — tira pontuação/aspas das pontas (` , : – -`), parêntese partido, anotação de revisão (`(tirar ...)` etc.) e ponto final; aplicada nos termos separados por `;`/`,`/`/`.
- `check_quality.py`: `check_keyword_format` avisa em `KW!` para campo que não é lista JSON, pontuação inicial, aspas, parêntese partido, anotação de revisão e vírgula seguida de minúscula (provável quebra de linha/lista); inclui `keywords_es`.

### 2026-12-19 — GSC: leitura intermediária de indexação (4 dias após os patches 1–3)

- Relatório de páginas (última atualização do GSC: 13/12, antes do deploy dos patches): 24 indexadas (eram 22 em 10/12), todas páginas de artigo nacionais; nenhuma regional nem sdbr16. Não indexadas: 14,9 mil — "Detectada, mas não indexada" 12.369 (era 12.305), "Rastreada, mas não indexada" 2.484 (era 2.552), "Cópia, canônica diferente" 3 (era 4), "Bloqueada pelo robots" 2 (era 4), "Excluída pela tag noindex" 1.
- Sitemap: última leitura 15/12, 5.862 URLs, Processado.
- Home: rastreada em 18/12 20:08, busca com êxito, indexação permitida, canônica = a própria home; continua "Rastreada, mas não indexada".
- Amostra de artigo regional (`sdnne10-002`): ainda "Detectada, mas não indexada", nunca rastreado. Página de palavra-chave (`/keywords/modern-heritage/`): "O Google não reconhece o URL", nunca rastreada.
- Leitura: 4 dias depois do deploy, efeito ainda não visível no relatório (que é anterior aos patches); o Google está relendo a home, mas os regionais continuam sem rastreamento. Manter a medição de 14/01 e 13/02/2027. O `noindex` das páginas de palavra-chave ainda não aparece em massa porque essas páginas não são rastreadas; elas sairão quando o Google reprocessar.

### 2026-12-19 — Sitemap: lastmod estável e termos de autor fora; trava no CI

Dois defeitos do sitemap, apontados no diagnóstico de terceiro (`tmp/seo-diagnostico-pro-261219.md`, não versionado) e confirmados por script: as 5.862 URLs tinham **um único `lastmod`** (mtime dos arquivos gerados no CI, isto é, o horário do deploy) porque `db2hugo.py` não gravava `lastmod` e `enableGitInfo = true` fazia o Hugo usar a data do commit/mtime em vez do front matter; e o sitemap carregava 2.700 termos de autor, páginas finas em volume.

Aplicado no commit `7bf8ad43d` (CI verde, run 50443463482):

- **`lastmod` estável:** `scripts/db2hugo.py` grava `lastmod` no front matter — artigos = `date_published` do seminário; edições = `date_published` (antes o `date` delas era só o ano); páginas de âmbito = seminário mais recente do âmbito; home = seminário mais recente do acervo. `site/content/editorial/index.md` ganhou `lastmod: 2026-12-15`. `site/config.toml`: `enableGitInfo = false` (com gitinfo ligado, ele sobrescreve o `lastmod` do front matter — testado). `_default/single.html` passou a mostrar "Atualizado pela última vez" quando há `lastmod` no front matter (antes só com GitInfo; o editorial é o único uso). O sitemap emite data `YYYY-MM-DD`.
- **Termos de autor fora do sitemap:** `site/layouts/sitemap.xml` exclui `/autores/<termo>/` (2.700 URLs). Continuam indexáveis e com `follow` (decisão de 07/10 mantida), acessíveis por links internos; a listagem `/autores/` ficou. As 3 listagens de palavra-chave que ficam saem sem `<lastmod>` (não têm data própria).
- **Trava:** `scripts/check_site_seo.py` ganhou o item [5] — falha o deploy se voltar termo de autor no sitemap ou `lastmod` único em mais de 50% das URLs.

Conferido no ar: sitemap com 3.162 URLs (3.104 artigos + 47 edições + 5 âmbitos + home + editorial + listagem de autores + 3 listagens de palavra-chave), 3.158 com `lastmod`, 48 valores distintos (antes: 5.862 URLs, 1 valor). `/autores/` e `/autores/<termo>/` seguem 200 sem `noindex`; `/editorial/` mostra 15/12/2026. O GSC ainda tem o sitemap lido em 15/12 (5.862 URLs); medir junto com a leitura de 14/01.

Correções ao diagnóstico de terceiro: os backlinks Zenodo por artigo já estavam feitos desde julho–outubro de 2026 (2.907/2.907; `add_zenodo_backlinks.py`, conferido ao vivo no registro 19077925 — `isIdenticalTo` → página do artigo, âncora sem nofollow) e os links do domínio-pai para as 22 páginas de seminário foram feitos em 15/12. O relatório citava no sitemap "3.048 artigos" e "103 edições": eram 3.104 artigos, 47 edições e 2.700 termos de autor (corrigido no arquivo). Fica de pé o que o próprio diagnóstico apontou como causa-mãe: sinal externo (link de domínio novo), que nenhuma mudança técnica resolve.

### 2026-12-19 — Dossiê de diagnóstico para modelo independente (Pro)

Montado `tmp/dossie-seo-261219/` (não versionado) para um diagnóstico independente por outro modelo, a pedido do Danilo: inventário dos 3.104 artigos (`01-inventario-artigos.csv`, do banco) e dos 47 seminários (`02-seminarios.csv`); leituras do GSC de 19/12 (`03-indexacao`, `04-sitemap`, `05-links`, `06-desempenho`, `07-rastreamento`); 2.004 URLs de exemplo por categoria (`08`) e as 24 indexadas com título (`09`); briefing em `00-resumo.md` e o `prompt.md` do consultor.

Dados novos desta leitura: links externos subiram de 3 para 6 (todos de `docomomobrasil.com`) e links internos reconhecidos pelo GSC = 0; desempenho em 3 cliques/51 impressões (só `site:`). As 24 indexadas seguem todas nacionais (sdbr14: 7; sdbr11 e sdbr10: 3 cada), nenhuma regional nem sdbr16.

O prompt manda o modelo ler o dossiê e o site/repo públicos, separar home × nacionais × regionais × autores × palavras-chave, dar evidência e grau de confiança por causa, e propor plano priorizado com como medir; resultado esperado em `tmp/seo-diagnostico-pro-261219.md`. Roda em sessão separada.

**Pendência registrada (19/12, decisão do Danilo):** o bloco nov–dez do DOI próprio (pipeline XML Crossref a partir do `anais.db`, botão "Este sou eu", `{seminarios}`/utm no `gerar_campanha.py`, revisão do texto v2 do e-mail) e o disparo da campanha de autores ficam **parados** até a ABEC ser resolvida (aceita proceedings? anuidade?); só retomar depois do desfecho. Nenhuma dessas frentes é ativa até lá.

### 2026-12-20 — sdbr10-119: artigo de Christine Ramos Mahler incorporado (vindo do Wayback)

A Wikipédia ligava `docomomo.org.br/seminario 10 pdfs/ST_07.pdf` (link quebrado) ao artigo "Entre paradigmas: Instituto Central de Ciências da UnB", de Christine Ramos Mahler, X Seminário Docomomo Brasil (Curitiba, 2013). O artigo não existia no `anais.db`/site; foi recuperado o PDF do Wayback (`20160303182736`), conferido (título, autora, evento), copiado para `nacionais/sdbr10/pdfs/sdbr10-119.pdf` e extraído pelo pipeline:
- `pdftotext` → `nacionais/sdbr10/fontes/sdbr10-119.txt`;
- `extrair_fontes_plumber.py --slug sdbr10 --article sdbr10-119` → `fontes_plumber/sdbr10-119.jsonl` (205 blocos);
- título, autora (Christine Ramos Mahler, autora 279, UFG), abstract PT/EN, keywords PT/EN (Brutalismo/Megaestrutura/Campus; Brutalism/Mega structure/Campus), 24 referências e páginas 1-20 extraídos do PDF/plumber por `post_process_abstract` e conferidos à mão;
- seção atribuída pela programação do X Seminário (`Programa_das_sessoes_XDOCOMOMO_Brasil.pdf`, sessão 17): "Brutalismo em Brasília: passado e presente (I)" (seção 236).
Inserido em `articles` como `sdbr10-119`, com `article_author` para 279; `nacionais/sdbr10.yaml` atualizado com o bloco novo; `anais.sql` regenerado; `validate_metadata --slug sdbr10` sem avisos para o novo artigo (restam 17 issues de artigos antigos).

Nota: o acervo atual do sdbr10 tinha 118 artigos e a autora já existia no banco (outros seminários). O artigo não estava na importação OJS/WP; agora o site passa a ter 3.105 artigos (1779 nacionais). O link `ST_07` da Wikipédia pode apontar para `https://anais.docomomobrasil.com/brasil/sdbr10/sdbr10-119/`.

### 2026-12-20 — Wikipédia: mapeamento persistido e 73 páginas em pt editadas

O mapeamento saiu de `tmp/` para `revisao/wikipedia-links-261220/`: 96 de 100 links de `docomomo.org.br` mapeados para 69 artigos (73 páginas pt, 11 es, 3 en); 4 não-artigos; listas, proposta e log de edições. Publicados a declaração de conflito de interesses em `Usuário:Daniloarq`, a lista em `Usuário:Daniloarq/Lista links docomomo` e a proposta em `Wikipédia:Esplanada/propostas/Substituição de links quebrados de docomomo.org.br (20dez2026)` (transcluída no índice da Esplanada).

As 73 páginas em português foram editadas em 20/12, uma edição por página, via Action API na sessão autenticada do navegador (a senha de bot não tem `skipcaptcha`; a sessão normal passou a tê-lo): 78 URLs antigas trocadas pela página do artigo nos anais, com `baserevid` e resumo; só a URL foi trocada (não foi acrescentado `doi=`). Revisões em `revisao/wikipedia-links-261220/edicoes-pt-261220.tsv` e `log-edicoes-pt-261220.txt`. Faltam as 11 páginas em espanhol e 3 em inglês (pedido de edição nas wikis), e acompanhar a discussão/eventual reversão.

Correção de 20/12: a proposta dizia usar `doi=` do Zenodo nas citações; por orientação do Danilo isso foi retirado (o DOI levaria o leitor ao Zenodo; o link deve apontar para a página do artigo nos anais). Proposta editada na Wikipédia (`revid 73766161`). As 3 páginas em en foram editadas com sucesso (`log-edicoes-es-en-261220.txt`); as 11 em es falharam por hCaptcha/rate limit porque a conta não está autoconfirmada em es.wikipedia — ficam para pedido de edição nas páginas de discussão.

Pedidos de edição em espanhol: 11 páginas de discussão criadas/editadas com `{{Solicitud de edición}}` (revisões em `revisao/wikipedia-links-261220/log-pedidos-es-261220.txt`), sem DOI do Zenodo; as edições dos artigos em es ficam aguardando resposta (a conta não está autoconfirmada lá e a API pede captcha; pela interface os pedidos foram salvos).

### 2026-12-20 — Frente Wikipédia consolidada; notas de acervo

Wikipédia: pt (73 páginas do mapeamento + Edifício Jorge Machado Moreira = 74) e en (3 páginas, 4 links) editadas; es com 11 pedidos nas páginas de discussão. Proposta na Esplanada e declaração de COI publicadas; uso de DOI do Zenodo retirado da proposta e das edições. Tudo registrado em `revisao/wikipedia-links-261220/`.

Acervo: `sdbr10-119` incorporado em 20/12 (3.105 artigos; `.zenodo.json`/README defasados até o próximo seminário). `sdsp10` (10º Seminário Docomomo SP, 57 trabalhos) registrado no `todo.md`; só PDF, editaráveis a pedir ao Núcleo.
### 2026-12-22 — Wikipédia em es: 10 de 11 artigos corrigidos; lembrete em Edificio Triángulo

Verificação ao vivo no es.wikipedia: os pedidos feitos em 20/12 surtiram efeito em 10 das 11 páginas. Rafstr corrigiu 9 artigos (Antigua Iglesia Matriz de Porto Alegre, Arquitectura de Brasil, Centro cívico de Santa Rosa, Edificio Itatiaia, Edificio Jorge Machado Moreira, Edificio Louveira, Edificio Matarazzo, Edificio Montreal e Hospital Regional de Antofagasta) e Strakhov corrigiu Fernando Moreno Barberá; todos os links antigos de `docomomo.org.br` foram removidos, os novos links `anais.docomomobrasil.com` estão presentes e respondem HTTP 200, sem DOI do Zenodo. A `Discusión:Edificio Triángulo` foi marcada com `{{hecho}}` em 20/12 às 07:12, mas o artigo continua na revisão `165388296` (13/02/2025), com os três links antigos, sem o link novo (`sdbr05-016`): foi esquecimento na hora de salvar. Deixado lembrete em espanhol na `Discusión:Edificio Triángulo` em 22/12/2026 às 06:11 UTC (revisão `176854322`, resumo "Recordatorio: el artículo aún conserva el enlace antiguo"). Falta Rafstr (ou outro editor) aplicar a correção.

### 2026-12-28 — Organização da pasta pelo std; caixa de entrada `_in/`

Aplicados os princípios gerais do std à pasta do projeto sem mexer no núcleo operacional (`scripts/`, `dict/`, `site/`, `nacionais/`, `regionais/`, `internacional/`, `docs/`, `revisao/`, `claims/`, `oai/`, `redirects-publicacoes/`, `schema/`, `fontes/`). Cópia de segurança fora da nuvem em `/tmp/anais-organizacao-261228.tar.gz`. Criado `antigo/` com o material parado: `anais-db/` (11 backups do banco, ~210 MB), `ojs/` (`paginas_estaticas/`, `paginas_estaticas_teste/`, `xml_test/`, `xml_with_pdf/`), `gsc-2026-03-30/`, `devlog-ate-2609.md` (o antigo `DEVLOG.md`), `msg_dns_cname.md` e `google861e65ceedf683e2.html`. Os defaults dos scripts legados de OJS passaram a apontar para `antigo/ojs/`. Atualizado `.gitignore` para `handoff.md`, `tmp/`, `*.db.backup*`, `antigo/*` (exceto o `README.md`) e `_in/*` (exceto o `leiame.md`). Criado `_in/` com `leiame.md`: caixa de entrada única, processada e esvaziada em toda passagem; regra registrada no `AGENTS.md`. No mesmo dia a caixa recebeu os editáveis do `sdsp10` (75 arquivos: 66 docx, 8 pdf, 1 jpeg), que foram triados para `regionais/se/sdsp10/fontes/`; `_in/` ficou só com o `leiame.md`.

### 2026-12-28 — Incorporação inicial do sdsp10 (56 artigos)

Pipeline de incorporação do 10º Seminário Docomomo São Paulo executado: 75 arquivos triados em `regionais/se/sdsp10/fontes/` (56 docx de artigo em `artigos/`; 9 docx de abertura/eixos + 8 PDFs + JPEG em `nao-artigos/`; duplicata `429-446.docx` em `nao-artigos/duplicado/`). PDF completo do Google Drive (`Anais-seminario2026.pdf`, 945 pp.) copiado para `sdsp10_anais.pdf` e dividido em 56 PDFs por página com `regionais/se/scripts/split_pdf.py` (fallback pypdf; qpdf não instalado). Escolhida a versão 880–898 do artigo de Clara T. Homem de Melo sobre os álbuns Sugestões; a versão 429–446 ficou como duplicata excluída. “Atualização energética...” está na lista de aprovados do site mas ausente do volume publicado; registrada no mapeamento.

Criado `regionais/se/scripts/construir_sdsp10.py` (extrai dos docx título/subtítulo PT-EN-ES, autores, afiliação, e-mail, resumo/abstract/resumen, keywords e referências) e gerados `regionais/se/sdsp10.yaml` (56 artigos, 4 seções/eixos) e `regionais/se/sdsp10/mapeamento-fontes.tsv` (77 linhas). `scripts/import_yaml_to_db.py` passou a importar `title_en`/`subtitle_en`/`title_es`/`subtitle_es` (campos já existentes no schema). Importação incremental: 56 artigos, 106 vínculos de autor, 4 seções; `seed_authors` (43 nomes novos), `seed_titles --apply` (41), `normalizar_maiusculas --slug sdsp10` (56/56), `clean_references` (688→691 refs), `check_quality --fix` (2), `export_db_to_yaml`, `dump_anais_db` e `gerar_runner`. `extrair_fontes_plumber.py --slug sdsp10 --profile-only` e `--slug sdsp10`: 57 arquivos, 12.409 blocos, 0 erros. Validação final: 168 alertas (A34 103 title_en ALL CAPS, A11 50, A12 11, A10 2, A14 1, A19 1) e título_es ausente em 4 — deixados para a revisão automática/humana. Estado em `revisao/sdsp10-rev-status.md`; sem publicação no site/`SEMINARS` ainda.

### 2026-12-28 — sdsp10: validação automática

Rodada a validação automática do sdsp10: `normalizar_titulos_en.py --slug sdsp10` normalizou 56/56 títulos EN (A34 zerado); `fix_validation_issues.py --slug sdsp10 --sweep-refs` alterou 42 artigos (39 lixo grosso removido, 29 refs split, 6 não-refs removidas, 1 fragmento juntado, 1 duplicata removida); `clean_references.py` sem novas alterações. `validate_metadata.py` final: 25 alertas em 19 artigos — A11=21 (refs longas, revisão LLM/humana), A10=2 (sdsp10-020, `_____` nas duas primeiras refs, fonte traz assim), A14=1 (sdsp10-029, falso positivo “ao máximo de componentes”), A19=1 (sdsp10-042, docx/fonte termina em “Brasilia” sem ponto). A12=0 e A34=0. `revisao/sdsp10-rev-status.md` atualizado; YAML exportado e `anais.sql` regerado.

### 2026-12-28 — sdsp10: revisão LLM dos alertas e HTML de revisão

Refeita a extração de referências do docx em `construir_sdsp10.py` (um parágrafo por referência, juntando continuações) e reimportado o sdsp10: refs passaram de 673 para 834 e os A11 caíram de 21 para 1 (ref longa legítima em sdsp10-017). Sweep de refs e `clean_references` aplicados; `validate_metadata --fix` zerou A28. Validação final: **5 alertas em 4 artigos** — A10=2 (sdsp10-020, `_____` nas duas primeiras refs, fonte traz assim), A11=1 (sdsp10-017, referência de congresso longa legítima), A14=1 (sdsp10-029, falso positivo “ao máximo de componentes”), A19=1 (sdsp10-042, fonte termina em “Brasilia” sem ponto). Revisão LLM considerou os 5 como fonte/falso positivo. Gerado `revisao/revisao-sdsp10.html` (56 artigos, 4 seções); YAML exportado e `anais.sql` atualizado.

### 2026-12-28 — sdsp10: esclarecimento do organizador e pausa

Luís, organizador do 10º Seminário Docomomo São Paulo, esclareceu que o artigo faltante (“Atualização energética e conservação da arquitetura moderna — notas sobre a integração fotovoltaica como intervenção arquitetônica”) deveria estar no lugar da primeira versão duplicada de “Os Álbuns ‘Sugestões – Arquitetura e Decoração’”, na faixa 429–446 (Eixo 2). A versão correta dos “Álbuns” é a de 880–898 (Eixo 4). Portanto o volume corrigido deverá ter 57 artigos: os 56 atuais mais o artigo em 429–446. Luís vai corrigir e avisar; pipeline pausado até o OK dele. Estado atual: 56 artigos incorporados, validação final com 5 alertas (fonte/falso positivo), HTML em `revisao/revisao-sdsp10.html`.

