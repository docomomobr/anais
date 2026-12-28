#!/usr/bin/env python3
"""Constrói o YAML do 10º Seminário Docomomo São Paulo (sdsp10) a partir
dos editáveis (.docx) em regionais/se/sdsp10/fontes/artigos/.

Decisões de 28/12/2026:
- 56 artigos publicados no volume, na ordem das páginas;
- o arquivo 429-446.docx (Eixo 2) é duplicata da versão 880-898.docx
  (Eixo 4); a versão 880-898 foi escolhida e a 429-446 está preservada em
  fontes/nao-artigos/duplicado/;
- "Atualização energética..." consta da lista de aprovados do site mas não
  existe no volume; fica registrada como pendência no mapeamento.

Gera:
- regionais/se/sdsp10.yaml
- regionais/se/sdsp10/mapeamento-fontes.tsv
"""

import argparse
import os
import re
import sqlite3
import sys
import unicodedata
from collections import OrderedDict

import yaml
from docx import Document

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(BASE, 'scripts'))
from extrair_metadados_doc import extract_metadata  # noqa: E402

SLUG = 'sdsp10'
SEM_DIR = os.path.join(BASE, 'regionais', 'se', SLUG)
FONTES_DIR = os.path.join(SEM_DIR, 'fontes')
ARTIGOS_DIR = os.path.join(FONTES_DIR, 'artigos')
YAML_PATH = os.path.join(BASE, 'regionais', 'se', f'{SLUG}.yaml')
MAP_PATH = os.path.join(SEM_DIR, 'mapeamento-fontes.tsv')
DB_PATH = os.path.join(BASE, 'anais.db')

SECOES = {
    1: 'Eixo 1 — Políticas de preservação e disputas contemporâneas em torno do patrimônio moderno',
    2: 'Eixo 2 — Ética, teoria e deontologia da conservação da arquitetura e da cidade modernas',
    3: 'Eixo 3 — Arquitetura e urbanismo modernos e transformação da cidade contemporânea',
    4: 'Eixo 4 — Ativismo urbano, participação social e memória coletiva na preservação do movimento moderno',
}

MISSING = 'ATUALIZAÇÃO ENERGÉTICA E CONSERVAÇÃO DA ARQUITETURA MODERNA – NOTAS SOBRE A INTEGRAÇÃO FOTOVOLTAICA COMO INTERVENÇÃO ARQUITETÔNICA'

PARTICULAS = {'de', 'da', 'do', 'das', 'dos', 'e'}

# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------

class OrderedDumper(yaml.SafeDumper):
    pass


def _dict_representer(dumper, data):
    return dumper.represent_mapping('tag:yaml.org,2002:map', data.items())


OrderedDumper.add_representer(OrderedDict, _dict_representer)


def clean_text(s):
    s = (s or '').replace('\u00a0', ' ').replace('\u200b', '')
    s = s.replace('\t', ' ')
    s = re.sub(r'[ ]+', ' ', s)
    return s.strip()


def norm_tokens(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode()
    s = re.sub(r'[^a-z0-9]+', ' ', s.lower())
    return [t for t in s.split() if t and t not in {'de', 'da', 'do', 'das', 'dos', 'e'}]


def name_case(s):
    words = []
    for w in clean_text(s).split():
        lw = w.lower()
        if lw in PARTICULAS:
            words.append(lw)
        elif len(w) == 1:
            words.append(w.upper())
        elif re.match(r'^[A-Z]\.$', w):
            words.append(w)
        elif '-' in w:
            words.append('-'.join(p[:1].upper() + p[1:].lower() if p.lower() not in PARTICULAS else p.lower()
                                 for p in w.split('-')))
        else:
            words.append(lw[:1].upper() + lw[1:])
    return ' '.join(words)


def parse_pages(filename):
    m = re.match(r'^(\d+)(?:-(\d+))?', os.path.basename(filename))
    if not m:
        return '', None
    start = int(m.group(1))
    end = int(m.group(2)) if m.group(2) else start
    return f'{start}-{end}', end - start + 1


def split_title_subtitle(paras):
    lines = []
    for p in paras:
        for line in p.split('\n'):
            line = clean_text(line)
            if line:
                lines.append(line)
    if not lines:
        return '', None
    text = ' '.join(lines)
    if ':' in text:
        title, subtitle = text.split(':', 1)
        title = title.strip()
        subtitle = subtitle.strip() or None
    elif len(lines) > 1:
        title = lines[0]
        subtitle = ' '.join(lines[1:]).strip() or None
    else:
        title = text
        subtitle = None
    return title.rstrip('.').strip(), (subtitle.rstrip('.').strip() if subtitle else None)


def detect_lang(text):
    t = norm_tokens(text)
    sets = {
        'en': {'the', 'of', 'and', 'for', 'in', 'with', 'between', 'from', 'modern', 'architecture',
               'heritage', 'preservation', 'city', 'century', 'on', 'at', 'to', 'a', 'an', 'its'},
        'es': {'el', 'la', 'los', 'las', 'del', 'en', 'y', 'para', 'por', 'con', 'entre', 'arquitectura',
               'patrimonio', 'moderno', 'moderna', 'preservacion', 'conservacion', 'ciudad', 'siglo', 'una', 'un'},
        'pt': {'o', 'a', 'os', 'as', 'em', 'e', 'para', 'por', 'com', 'entre', 'arquitetura', 'patrimonio',
               'moderno', 'moderna', 'preservacao', 'conservacao', 'cidade', 'seculo', 'uma', 'um'},
    }
    score = {k: sum(1 for w in t if w in ws) for k, ws in sets.items()}
    best = max(score, key=score.get)
    if score[best] == 0:
        return None
    return best


def parse_author_name(family_raw, given_raw):
    family_raw = clean_text(family_raw)
    given_raw = clean_text(given_raw).rstrip('.')
    return name_case(family_raw), name_case(given_raw)


def get_db_authors():
    if not os.path.exists(DB_PATH):
        return []
    con = sqlite3.connect(DB_PATH)
    rows = con.execute('SELECT id, givenname, familyname, email, orcid FROM authors').fetchall()
    con.close()
    return rows


def match_db_author(rows, family, given):
    src_tokens = set(norm_tokens(f'{given} {family}'))
    if not src_tokens:
        return None
    # exact token set (nomes completos com mesmo conjunto de tokens)
    hits = []
    for aid, gn, fn, email, orcid in rows:
        toks = set(norm_tokens(f'{gn} {fn}'))
        if toks == src_tokens:
            hits.append((aid, gn, fn, email, orcid))
    if len(hits) == 1:
        return hits[0]
    return None


def affiliation_sigla(text):
    text = clean_text(text)
    if not text:
        return ''
    # sigla explícita entre parênteses
    for m in re.findall(r'\(([A-Z][A-Z0-9.\-/]{1,14})\)', text):
        return m
    # nomes por extenso mais frequentes
    full = text.lower()
    if 'instituto de arquitetura e urbanismo' in full and 'são paulo' in full:
        return 'IAU-USP'
    if 'faculdade de arquitetura e urbanismo' in full and 'são paulo' in full:
        return 'FAU-USP'
    if 'universidade estadual de campinas' in full or 'unicamp' in full:
        return 'UNICAMP'
    if 'universidade estadual de maringá' in full or 'uem' in full:
        return 'UEM'
    if 'universidade estadual de londrina' in full or 'uel' in full:
        return 'UEL'
    if 'universidade federal de santa maria' in full or 'ufsm' in full:
        return 'UFSM'
    if 'universidade federal do rio grande do sul' in full or 'ufrgs' in full:
        return 'UFRGS'
    if 'universidade federal do rio de janeiro' in full or 'ufrj' in full:
        return 'UFRJ'
    if 'universidade federal de alagoas' in full or 'ufal' in full:
        return 'UFAL'
    if 'universidade federal de pernambuco' in full or 'ufpe' in full:
        return 'UFPE'
    if 'universidade federal da bahia' in full or 'ufba' in full:
        return 'UFBA'
    if 'universidade federal de minas gerais' in full or 'ufmg' in full:
        return 'UFMG'
    if 'universidade federal de viçosa' in full or 'ufv' in full:
        return 'UFV'
    if 'universidade federal do paraná' in full or 'ufpr' in full:
        return 'UFPR'
    if 'universidade federal da integração latino-americana' in full or 'unila' in full:
        return 'UNILA'
    if 'universidade são judas tadeu' in full or 'usjt' in full:
        return 'USJT'
    if 'universidade presbiteriana mackenzie' in full or 'mackenzie' in full:
        return 'MACKENZIE'
    if 'centro universitário central paulista' in full or 'unicep' in full:
        return 'UNICEP'
    # sigla solta conhecida no texto
    m = re.search(r'\b(UF[A-Z]{1,6}|IAU(?:-USP)?|USP|UNICAMP|UEM|UEL|UFRGS|PROPAR(?:-UFRGS)?|UFRJ|PROURB|'
                  r'FAU(?:-?USP)?|FECFAU|USJT|UNISINTA|UNICEP|MACKENZIE|UNESP|UFSM)\b', text)
    return m.group(1) if m else ''


def split_keywords(val):
    """Normaliza palavras-chave extraídas do docx em lista (fonte usa ponto)."""
    if not val:
        return None
    if isinstance(val, list):
        raw = val
    else:
        raw = [val]
    out = []
    for item in raw:
        item = clean_text(str(item)).strip().rstrip('.')
        if not item:
            continue
        # fonte usa ponto como separador; vírgula/ponto-e-vírgula também
        parts = re.split(r'\s*[.;]\s*', item) if re.search(r'[.;]', item) else [item]
        if len(parts) == 1 and ',' in item:
            parts = re.split(r'\s*,\s*', item)
        for part in parts:
            part = clean_text(part).strip(' .,;')
            if part and len(part) > 1:
                out.append(part)
    return out or None


def parse_authors(paras, db_authors):
    authors = []
    current = None
    for raw in paras:
        text = clean_text(raw)
        if not text:
            continue
        lines = [clean_text(l) for l in raw.split('\n') if clean_text(l)]
        first = lines[0] if lines else ''
        m = re.match(r"^([A-ZÀ-Ý][A-ZÀ-Ý\s\.'\-–]+),\s*(.+)$", first)
        if m and m.group(1).strip().isupper() and '@' not in first:
            family_raw = m.group(1).strip()
            given_raw = m.group(2).strip()
            # família: se houver partícula, o sobrenome é o último termo;
            # compostos sem partícula (hispânicos) ficam inteiros
            fam_words = family_raw.split()
            if any(w.lower() in PARTICULAS for w in fam_words) and len(fam_words) > 1:
                family = name_case(fam_words[-1])
                given = f'{given_raw} {" ".join(fam_words[:-1])}'
            elif len(fam_words) > 1 and '-' not in family_raw:
                family = name_case(' '.join(fam_words))
                given = given_raw
            else:
                family = name_case(family_raw.replace('-', ' '))
                given = given_raw
            given = name_case(given)
            db = match_db_author(db_authors, family, given)
            if db:
                _, given, family, _, _ = db
            aff_text = '\n'.join(lines[1:])
            current = {
                'givenname': given,
                'familyname': family,
                'affiliation': '',
                'email': '',
                'orcid': None,
                'bio': None,
                'country': 'BR',
                'primary_contact': len(authors) == 0,
                '_aff_text': aff_text,
            }
            authors.append(current)
        elif current is not None:
            current['_aff_text'] = (current['_aff_text'] + '\n' + text).strip()
    for a in authors:
        aff = a.pop('_aff_text', '')
        m = re.search(r'[\w.+-]+@[\w.-]+\.\w+', aff)
        if m:
            a['email'] = m.group(0)
            aff = aff[:m.start()] + ' ' + aff[m.end():]
        a['affiliation'] = affiliation_sigla(aff)
    return authors


def load_docx(path):
    doc = Document(path)
    items = []
    for p in doc.paragraphs:
        t = clean_text(p.text)
        if not t:
            continue
        run = p.runs[0] if p.runs else None
        italic = bool(run.italic) if run is not None else False
        sizes = [r.font.size.pt for r in p.runs if r.font.size]
        items.append({'text': p.text, 'clean': t, 'italic': italic,
                      'size': max(sizes) if sizes else None,
                      'style': p.style.name if p.style else ''})
    return items


def extract_references(items):
    """Extrai referências respeitando um parágrafo por referência do docx.

    O extrator genérico de `extrair_metadados_doc` junta referências
    subsequentes quando o início não parece ABNT; aqui cada parágrafo após
    "Referências" é uma referência, salvo continuações óbvias (p., v.,
    Disponível, Acesso, DOI etc.).
    """
    refs = []
    start = None
    for i, it in enumerate(items):
        t = it['clean'].strip()
        if re.match(r'^(?:REFERÊNCIAS|Referências|REFERENCIAS|Referencias|'
                    r'REFERÊNCIAS\s+BIBLIOGRÁFICAS|Referências\s+[Bb]ibliográficas|'
                    r'BIBLIOGRAFIA|Bibliografia|REFERENCES|References|'
                    r'BIBLIOGRAPHIC\s+REFERENCES)\s*[:\.]?\s*$', t, re.I):
            start = i
    if start is None:
        return None
    cont = re.compile(r'^(?:Dispon[ií]vel|Acesso|In:|DOI\b|ISBN\b|ISSN\b|'
                      r'p\.|p\s|v\.|n\.|vol\.|http\b|www\.|[a-záéíóúâêôãõç]|'
                      r'\d)')
    for it in items[start + 1:]:
        t = it['clean'].strip()
        if not t:
            continue
        if refs and (cont.match(t) or len(t) < 18):
            refs[-1] = (refs[-1] + ' ' + t).strip()
        else:
            refs.append(t)
    # ultrapassagens de segurança: remover eventuais restos de cabeçalho
    refs = [r.strip() for r in refs if len(r.strip()) > 5]
    return refs or None


def parse_article(path, art_id, db_authors):
    items = load_docx(path)
    paras = [x['clean'] for x in items]
    # índice do primeiro RESUMO
    resumo_idx = next((i for i, p in enumerate(paras)
                       if re.match(r'^\s*(RESUMO|Resumo)\s*[:\-—]?\s*$', p)), None)
    if resumo_idx is None:
        raise ValueError(f'{path}: RESUMO não encontrado')
    pre = items[:resumo_idx]
    # eixo
    eixo_num = None
    eixo_idx = None
    for i, it in enumerate(pre):
        m = re.match(r'^\s*(?:EIXO|Eixo)\s*:?\s*0?([1-4])', it['clean'])
        if m:
            eixo_num = int(m.group(1))
            eixo_idx = i
            break
    if eixo_num is None:
        raise ValueError(f'{path}: EIXO não encontrado')
    after_eixo = pre[eixo_idx + 1:]
    # título principal = parágrafos não-itálicos iniciais
    it_italic = next((i for i, it in enumerate(after_eixo) if it['italic']), len(after_eixo))
    title_paras = [it['clean'] for it in after_eixo[:it_italic]]
    # traduções = parágrafos itálicos até o primeiro não-itálico
    rest = after_eixo[it_italic:]
    it_non = next((i for i, it in enumerate(rest) if not it['italic']), len(rest))
    trans_paras = [it['clean'] for it in rest[:it_non]]
    author_paras = [it['clean'] for it in rest[it_non:]]

    title, subtitle = split_title_subtitle(title_paras)
    trans = {}
    for p in trans_paras:
        lang = detect_lang(p)
        tt, st = split_title_subtitle([p])
        if lang in ('en', 'es') and lang not in trans:
            trans[lang] = (tt, st)
        # se não detectou, tenta a ordem EN, ES
    if 'en' not in trans:
        for p in trans_paras:
            tt, st = split_title_subtitle([p])
            if detect_lang(p) != 'pt':
                trans['en'] = (tt, st)
                break
    if 'es' not in trans:
        for p in trans_paras:
            tt, st = split_title_subtitle([p])
            if detect_lang(p) == 'es':
                trans['es'] = (tt, st)
                break

    authors = parse_authors(author_paras, db_authors)
    pages, pages_count = parse_pages(path)
    meta = extract_metadata(paras)
    meta['references'] = extract_references(items)
    for k in ('keywords', 'keywords_en', 'keywords_es'):
        meta[k] = split_keywords(meta.get(k))
    art = OrderedDict([
        ('id', art_id),
        ('title', title),
        ('subtitle', subtitle),
        ('title_en', trans.get('en', ('', None))[0] or None),
        ('subtitle_en', trans.get('en', ('', None))[1] or None),
        ('title_es', trans.get('es', ('', None))[0] or None),
        ('subtitle_es', trans.get('es', ('', None))[1] or None),
        ('authors', authors),
        ('section', SECOES[eixo_num]),
        ('locale', 'pt-BR'),
        ('file', f'{art_id}.pdf'),
        ('pages', pages),
        ('pages_count', pages_count),
        ('abstract', meta.get('abstract')),
        ('abstract_en', meta.get('abstract_en')),
        ('abstract_es', meta.get('abstract_es')),
        ('keywords', meta.get('keywords')),
        ('keywords_en', meta.get('keywords_en')),
        ('keywords_es', meta.get('keywords_es')),
        ('references', meta.get('references')),
    ])
    return art


def issue_data():
    return OrderedDict([
        ('slug', 'sdsp10'),
        ('title', '10º Seminário Docomomo São Paulo, São Paulo, 2026'),
        ('subtitle', 'Patrimônio Moderno: tensões, permanências e desafios éticos de sua preservação'),
        ('description', 'Seminário DOCOMOMO São Paulo (10.: 2026 : São Paulo, SP). Anais do Seminário DOCOMOMO São Paulo [recurso eletrônico]: patrimônio moderno: tensões, permanências e desafios éticos de sua preservação, 12 a 15 de agosto de 2026 / organizadores: Luis Gustavo Lucatelli... [et al.]. São Carlos: IAU/USP, 2026. 944 p. ISBN: 978-85-66624-89-2.'),
        ('year', 2026),
        ('volume', 2),
        ('number', 10),
        ('date_published', '2026-08-12'),
        ('isbn', '978-85-66624-89-2'),
        ('publisher', 'IAU/USP'),
        ('editors', [
            'Luis Gustavo Lucatelli',
            'Ana Carolina Buim Azevedo Marques',
            'Fernanda Millan Fachi',
            'Jasmine Luiza Souza Silva',
            'Juliana Binotti Pereira Scariato',
            'Maísa Fonseca de Almeida',
        ]),
        ('source', 'https://www.nucleodocomomosp.com.br/10º-seminário-sp'),
        ('volume_pdf', 'sdsp10_anais.pdf'),
        ('sections', [{'title': t, 'abbrev': f'EIXO{n}-sdsp10'} for n, t in SECOES.items()]),
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    files = sorted((f for f in os.listdir(ARTIGOS_DIR) if f.endswith('.docx')),
                   key=lambda f: int(re.match(r'^(\d+)', f).group(1)))
    db_authors = get_db_authors()
    articles = []
    rows = []
    for idx, fname in enumerate(files, 1):
        art_id = f'{SLUG}-{idx:03d}'
        art = parse_article(os.path.join(ARTIGOS_DIR, fname), art_id, db_authors)
        articles.append(art)
        rows.append([fname, art_id, art['pages'], art['section'], art['title'], 'artigo'])
        print(f'{art_id}: {fname} | {art["pages"]} | {art["title"][:70]} | autores={len(art["authors"])} | '
              f'refs={len(art["references"] or [])} | abs={len(art["abstract"] or "")}c')

    # linhas dos não-artigos e das pendências
    nao_dir = os.path.join(FONTES_DIR, 'nao-artigos')
    for root, dirs, fs in os.walk(nao_dir):
        for f in sorted(fs):
            rel = os.path.relpath(os.path.join(root, f), nao_dir)
            rows.append([os.path.join('nao-artigos', rel), '', '', '', '', 'preservado em fontes/nao-artigos'])
    rows.append(['nao-artigos/duplicado/429-446.docx', '', '429-446', 'Eixo 2',
                 'Os Álbuns “Sugestões - Arquitetura e Decoração”: produção e difusão da arquitetura em meados do século XX',
                 'duplicado excluído (decisão de 28/12/2026; escolhida a versão 880-898)'])
    rows.append(['', '', '', '', MISSING, 'aprovado no site, ausente do volume publicado'])

    doc = OrderedDict([('issue', issue_data()), ('articles', articles)])
    if args.dry_run:
        print(f'\n[dry-run] {len(articles)} artigos; nada escrito')
        return
    with open(YAML_PATH, 'w', encoding='utf-8') as f:
        yaml.dump(doc, f, Dumper=OrderedDumper, default_flow_style=False,
                  allow_unicode=True, width=10000, sort_keys=False)
    with open(MAP_PATH, 'w', encoding='utf-8') as f:
        f.write('arquivo_original\tid_artigo\tpaginas\teixo\ttitulo\tstatus\n')
        for r in rows:
            f.write('\t'.join(str(x or '') for x in r) + '\n')
    print(f'\nYAML: {YAML_PATH} ({len(articles)} artigos)')
    print(f'Mapa: {MAP_PATH} ({len(rows)} linhas)')


if __name__ == '__main__':
    main()
