#!/usr/bin/env python3
"""Verifica problemas comuns de qualidade nos dados do anais.db.

Detecta padrões aprendidos nas revisões humanas:
- Abreviações de estado (UF) em minúscula
- Intervalos de datas com hífen em vez de en-dash
- Nomes de edifícios/instituições que deveriam ser capitalizados
- Keywords com prefixos numéricos
- Familynames com múltiplas palavras (possível erro de parsing)
- Bios com whitespace excessivo

Uso:
    python3 scripts/check_quality.py                    # todos os regionais
    python3 scripts/check_quality.py --slug sdnne10     # um seminário
    python3 scripts/check_quality.py --all               # todos (inclui nacionais)
    python3 scripts/check_quality.py --fix               # aplica correções automáticas
"""

import argparse
import json
import os
import re
import sqlite3
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'anais.db')

_VALID_COLS = frozenset({'title', 'subtitle', 'keywords', 'keywords_en'})

STATES = frozenset({
    'ac', 'al', 'am', 'ap', 'ba', 'ce', 'df', 'es', 'go', 'ma', 'mg', 'ms',
    'mt', 'pa', 'pb', 'pe', 'pi', 'pr', 'rj', 'rn', 'ro', 'rr', 'rs', 'sc',
    'sp', 'to',
})

# Palavras que precedem nomes próprios → capitalizar
BUILDING_GENERICS = [
    'edifício', 'escola', 'parque', 'igreja', 'teatro', 'museu', 'palácio',
    'hospital', 'residência', 'casa', 'conjunto', 'centro', 'vila', 'praça',
    'avenida', 'terminal', 'estação', 'instituto',
]


def check_lowercase_uf(val):
    """Encontra UFs em minúscula após separador (-, /, parênteses)."""
    fixes = []
    # Padrão: separador + 2 letras minúsculas que sejam UF válida
    for m in re.finditer(r'([-–/]\s*)([a-z]{2})(\s*[)\s,;.!?\']|$)', val):
        if m.group(2) in STATES:
            fixes.append((m.start(2), m.end(2), m.group(2).upper()))
    for m in re.finditer(r'(\(\s*)([a-z]{2})(\s*\))', val):
        if m.group(2) in STATES:
            fixes.append((m.start(2), m.end(2), m.group(2).upper()))
    return fixes


def check_lowercase_estado(val):
    """Encontra 'estado de/do/da + Nome' e 'município de/do/da + Nome' em minúscula."""
    fixes = []
    for m in re.finditer(r'\b(estado)(\s+d[eoa]s?\s+[A-Z])', val):
        fixes.append((m.start(1), m.end(1), 'Estado'))
    for m in re.finditer(r'\b(município)(\s+d[eoa]s?\s+[A-Z])', val):
        fixes.append((m.start(1), m.end(1), 'Município'))
    return fixes


def check_date_ranges(val):
    """Encontra intervalos YYYY-YYYY ou YYYY-YY com hífen em vez de en-dash."""
    fixes = []
    for m in re.finditer(r'(\d{4})-(\d{2,4})\b', val):
        year2 = int(m.group(2))
        # Verificar que é um intervalo de datas plausível
        if year2 >= 18 or (year2 >= 0 and year2 <= 99):
            fixes.append((m.start() + 4, m.start() + 5, '–'))
    return fixes


def check_building_names(val):
    """Encontra nomes de edifícios/instituições com genérico em minúscula."""
    issues = []
    for generic in BUILDING_GENERICS:
        pattern = re.compile(r'\b(' + re.escape(generic) + r')\s+([A-Z])', re.UNICODE)
        for m in pattern.finditer(val):
            # Verificar que não está no início da frase (já maiúscula)
            pos = m.start()
            if pos == 0:
                continue
            issues.append(f'{generic}→{generic.capitalize()} ({m.group()}...)')
    return issues


def check_numbered_keywords(val):
    """Encontra keywords com prefixos numéricos."""
    try:
        kws = json.loads(val)
        bad = [kw for kw in kws if kw and re.match(r'^\d+[.)\-]', kw.strip())]
        return bad
    except (json.JSONDecodeError, TypeError):
        return []



def check_keyword_format(val):
    """Problemas de formato em um campo de palavras-chave (texto ou lista JSON)."""
    if not val:
        return []
    val = val.strip()
    if not val.startswith('['):
        return ['não é lista JSON (texto corrido)']
    try:
        kws = json.loads(val)
    except json.JSONDecodeError:
        return ['JSON inválido']
    if not isinstance(kws, list):
        return ['não é lista']
    issues = []
    for k in kws:
        if not isinstance(k, str):
            continue
        s = k.strip()
        if re.match(r'^[,;:–—-]', s):
            issues.append(f'pontuação inicial: {s!r}')
        if s and s[0] in '“”"\'‘’':
            issues.append(f'aspas em volta: {s!r}')
        if (s.startswith('(') and ')' not in s) or (s.endswith(')') and '(' not in s):
            issues.append(f'parêntese partido: {s!r}')
        if re.search(r'\((?:tirar|revisar|conferir)', s, re.I):
            issues.append(f'anotação de revisão no campo: {s!r}')
        if re.search(r',\s+[a-zà-ú]', s):
            issues.append(f'vírgula seguida de minúscula (provável quebra de linha/lista): {s!r}')
    return issues

def check_multiword_familyname(givenname, familyname):
    """Verifica familynames com 3+ palavras (possível erro)."""
    words = familyname.split()
    if len(words) >= 3:
        return True
    return False


def check_bio_whitespace(bio):
    """Verifica bios com whitespace excessivo."""
    if bio and '  ' in bio:
        return True
    return False


def apply_text_fixes(val, fixes):
    """Aplica fixes (start, end, replacement) a um texto, do fim para o início."""
    result = val
    for start, end, repl in sorted(fixes, reverse=True):
        result = result[:start] + repl + result[end:]
    return result


def main():
    parser = argparse.ArgumentParser(description='Verificar qualidade dos dados')
    parser.add_argument('--slug', help='Verificar apenas este seminário')
    parser.add_argument('--all', action='store_true', help='Incluir nacionais')
    parser.add_argument('--fix', action='store_true', help='Aplicar correções automáticas (UF, en-dash)')
    args = parser.parse_args()

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        if args.slug:
            slugs = [args.slug]
        elif args.all:
            slugs = [r['slug'] for r in conn.execute('SELECT slug FROM seminars ORDER BY volume, number')]
        else:
            slugs = [r['slug'] for r in conn.execute(
                "SELECT slug FROM seminars WHERE slug NOT LIKE 'sdbr%' ORDER BY volume, number"
            )]

        total_issues = 0
        total_fixed = 0

        for slug in slugs:
            articles = conn.execute(
                'SELECT id, title, subtitle, keywords, keywords_en, keywords_es FROM articles WHERE seminar_slug=? ORDER BY id',
                (slug,)
            ).fetchall()

            slug_issues = 0

            for art in articles:
                for field in ['title', 'subtitle']:
                    if field not in _VALID_COLS:
                        raise ValueError(f"Invalid column: {field}")
                    val = art[field]
                    if not val:
                        continue

                    # UFs minúsculas
                    uf_fixes = check_lowercase_uf(val)
                    if uf_fixes:
                        new_val = apply_text_fixes(val, uf_fixes)
                        ufs = ', '.join(f.upper() for _, _, f in uf_fixes)
                        print(f'  UF  {art["id"]} {field}: {ufs}')
                        print(f'       {val[:120]}')
                        slug_issues += 1
                        if args.fix:
                            conn.execute(f'UPDATE articles SET {field}=? WHERE id=?', (new_val, art['id']))
                            total_fixed += 1

                    # Estado/Município
                    est_fixes = check_lowercase_estado(val)
                    if est_fixes:
                        new_val = apply_text_fixes(val, est_fixes)
                        print(f'  EST  {art["id"]} {field}: estado→Estado')
                        print(f'       {val[:120]}')
                        slug_issues += 1
                        if args.fix:
                            current = conn.execute(f'SELECT {field} FROM articles WHERE id=?', (art['id'],)).fetchone()[0]
                            new_val = apply_text_fixes(current, check_lowercase_estado(current))
                            conn.execute(f'UPDATE articles SET {field}=? WHERE id=?', (new_val, art['id']))
                            total_fixed += 1

                    # En-dash
                    dash_fixes = check_date_ranges(val)
                    if dash_fixes:
                        new_val = apply_text_fixes(val, dash_fixes)
                        print(f'  DASH {art["id"]} {field}: {val[:120]}')
                        slug_issues += 1
                        if args.fix:
                            # Re-read in case UF fix already applied
                            current = conn.execute(f'SELECT {field} FROM articles WHERE id=?', (art['id'],)).fetchone()[0]
                            new_val = apply_text_fixes(current, check_date_ranges(current))
                            conn.execute(f'UPDATE articles SET {field}=? WHERE id=?', (new_val, art['id']))
                            total_fixed += 1

                    # Nomes de edifícios (apenas alerta, não auto-fix)
                    bldg = check_building_names(val)
                    if bldg:
                        for b in bldg:
                            print(f'  BLDG {art["id"]} {field}: {b}')
                        slug_issues += len(bldg)

                # Keywords: numeradas e formato
                for kfield in ['keywords', 'keywords_en', 'keywords_es']:
                    bad_kws = check_numbered_keywords(art[kfield])
                    if bad_kws:
                        print(f'  KW#  {art["id"]} {kfield}: {bad_kws}')
                        slug_issues += 1
                    for issue in check_keyword_format(art[kfield]):
                        print(f'  KW!  {art["id"]} {kfield}: {issue}')
                        slug_issues += 1

            # Autores com familyname multi-palavra
            authors = conn.execute('''
                SELECT DISTINCT au.id, au.givenname, au.familyname
                FROM authors au JOIN article_author aa ON aa.author_id=au.id
                JOIN articles a ON a.id=aa.article_id
                WHERE a.seminar_slug=?
            ''', (slug,)).fetchall()

            for au in authors:
                if check_multiword_familyname(au['givenname'], au['familyname']):
                    print(f'  NAME {slug} author {au["id"]}: {au["givenname"]} | {au["familyname"]}')
                    slug_issues += 1

            # Bios com whitespace
            bios = conn.execute('''
                SELECT aa.article_id, au.givenname, au.familyname, aa.bio
                FROM article_author aa JOIN authors au ON au.id=aa.author_id
                JOIN articles a ON a.id=aa.article_id
                WHERE a.seminar_slug=? AND aa.bio IS NOT NULL
            ''', (slug,)).fetchall()

            for b in bios:
                if check_bio_whitespace(b['bio']):
                    print(f'  BIO  {b["article_id"]}: {b["givenname"]} {b["familyname"]} — whitespace excessivo')
                    slug_issues += 1

            if slug_issues:
                print(f'  === {slug}: {slug_issues} problemas ===\n')
            total_issues += slug_issues

        if args.fix:
            conn.commit()
            print(f'\nTotal: {total_issues} problemas encontrados, {total_fixed} corrigidos automaticamente')
        else:
            print(f'\nTotal: {total_issues} problemas encontrados')
            if total_issues:
                print('Use --fix para aplicar correções automáticas (UF, en-dash)')
    finally:
        conn.close()


if __name__ == '__main__':
    main()
