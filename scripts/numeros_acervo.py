#!/usr/bin/env python3
"""Números do acervo (seminários, artigos, autores, ORCID, tabela por âmbito) a partir do anais.db.

Fonte única dos números que aparecem em três lugares:
- site, página /editorial: shortcode `acervo`, que lê site/data/acervo.json (gerado no CI);
- .zenodo.json: descrição do dataset no Zenodo (chega lá só com release no GitHub);
- README.md: página do repositório.

Conta só os seminários publicados, isto é, os da lista SEMINARS do deploy.yml.

Uso:
    python3 scripts/numeros_acervo.py                         # mostra os números
    python3 scripts/numeros_acervo.py --data site/data/acervo.json   # grava o JSON do Hugo (o CI faz)
    python3 scripts/numeros_acervo.py --write                 # reescreve .zenodo.json e README.md
    python3 scripts/numeros_acervo.py --check                 # avisa se .zenodo.json ou README.md defasaram
"""
import argparse
import json
import os
import re
import sqlite3
import sys

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

# prefixo do slug -> rótulo, na ordem da tabela
AMBITOS = [
    ('sdbr', 'Nacional'),
    ('sdnne', 'Norte/Nordeste'),
    ('sdsul', 'Sul'),
    ('sdsp', 'São Paulo'),
    ('sdpr', 'Paraná'),
    ('sdrj', 'Rio de Janeiro'),
    ('sdmg', 'Minas Gerais'),
    ('idc', 'Internacional'),
]


def milhar(n):
    return f'{n:,}'.replace(',', '.')


def periodo(a, b):
    return str(a) if a == b else f'{a}–{b}'


def seminarios_publicados():
    wf = open(os.path.join(REPO, '.github', 'workflows', 'deploy.yml'), encoding='utf-8').read()
    m = re.search(r'SEMINARS:\s*>-\s*\n((?:\s+[a-z0-9 ]+\n)+)', wf)
    if not m:
        sys.exit('não achei a lista SEMINARS no deploy.yml')
    return m.group(1).split()


def calcular(db):
    slugs = seminarios_publicados()
    con = sqlite3.connect(db)
    q = ','.join('?' * len(slugs))
    anos = dict(con.execute(f'select slug, year from seminars where slug in ({q})', slugs))
    faltam = [s for s in slugs if s not in anos]
    if faltam:
        sys.exit(f'seminários do deploy.yml ausentes do banco: {faltam}')
    artigos = dict(con.execute(
        f'select seminar_slug, count(*) from articles where seminar_slug in ({q}) group by seminar_slug', slugs))
    autores, com_orcid = con.execute(f'''
        select count(*), sum(coalesce(orcid, '') != '') from authors where id in (
          select aa.author_id from article_author aa join articles a on a.id = aa.article_id
          where a.seminar_slug in ({q}))''', slugs).fetchone()
    con.close()

    ambitos = []
    for prefixo, rotulo in AMBITOS:
        ss = [s for s in slugs if s.startswith(prefixo)]
        if not ss:
            continue
        ys = [int(anos[s]) for s in ss]
        ambitos.append({'ambito': rotulo, 'seminarios': len(ss), 'artigos': sum(artigos.get(s, 0) for s in ss),
                        'periodo': periodo(min(ys), max(ys))})
    sem_ambito = [s for s in slugs if not any(s.startswith(p) for p, _ in AMBITOS)]
    if sem_ambito:
        sys.exit(f'seminário sem âmbito na tabela AMBITOS: {sem_ambito}')

    todos = [int(anos[s]) for s in slugs]
    return {
        'seminarios': len(slugs),
        'artigos': sum(artigos.get(s, 0) for s in slugs),
        'autores': autores,
        'orcid_pct': round(100 * com_orcid / autores),
        'ano_inicio': min(todos),
        'ano_fim': max(todos),
        'ambitos': ambitos,
    }


def frase(n, estilo):
    """'O acervo reúne…' em markdown ('md') ou HTML ('html')."""
    b = (lambda s: f'**{s}**') if estilo == 'md' else (lambda s: f'<strong>{s}</strong>')
    t = (f"O acervo reúne os anais de {b(str(n['seminarios']) + ' seminários')} — nacionais, regionais e "
         f"internacional — realizados entre {n['ano_inicio']} e {n['ano_fim']}, totalizando "
         f"{b(milhar(n['artigos']) + ' artigos')} de {b(milhar(n['autores']) + ' autores')}.")
    return t if estilo == 'md' else f'<p>{t}</p>'


def tabela_html(n):
    linhas = ['<table>', '<thead>', '<tr>', '<th>Âmbito</th>', '<th>Seminários</th>', '<th>Artigos</th>',
              '<th>Período</th>', '</tr>', '</thead>', '<tbody>']
    for a in n['ambitos']:
        linhas += ['<tr>', f"<td>{a['ambito']}</td>", f"<td>{a['seminarios']}</td>",
                   f"<td>{milhar(a['artigos'])}</td>", f"<td>{a['periodo']}</td>", '</tr>']
    return '\n'.join(linhas + ['</tbody>', '</table>'])


RE_ZENODO_ACERVO = re.compile(r'<p>O acervo reúne.*?</p>\s*<table>.*?</table>', re.S)
RE_ORCID = re.compile(r'Cerca de \d+% dos autores')
RE_README = re.compile(r'^O acervo reúne.*$', re.M)


def novo_zenodo(texto, n):
    if not RE_ZENODO_ACERVO.search(texto) or not RE_ORCID.search(texto):
        sys.exit('.zenodo.json: não achei o parágrafo "O acervo reúne…" com a tabela, ou a frase do ORCID')
    texto = RE_ZENODO_ACERVO.sub(lambda m: frase(n, 'html') + '\n' + tabela_html(n), texto, count=1)
    return RE_ORCID.sub(f"Cerca de {n['orcid_pct']}% dos autores", texto, count=1)


def novo_readme(texto, n):
    if not RE_README.search(texto):
        sys.exit('README.md: não achei a linha "O acervo reúne…"')
    return RE_README.sub(lambda m: frase(n, 'md'), texto, count=1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--db', default=os.path.join(REPO, 'anais.db'))
    ap.add_argument('--data', metavar='ARQ', help='grava o JSON lido pelo shortcode acervo do Hugo')
    ap.add_argument('--write', action='store_true', help='reescreve .zenodo.json e README.md')
    ap.add_argument('--check', action='store_true', help='avisa se .zenodo.json ou README.md defasaram')
    a = ap.parse_args()

    n = calcular(a.db)
    zpath, rpath = os.path.join(REPO, '.zenodo.json'), os.path.join(REPO, 'README.md')

    if a.data:
        os.makedirs(os.path.dirname(os.path.abspath(a.data)), exist_ok=True)
        with open(a.data, 'w', encoding='utf-8') as f:
            json.dump(n, f, ensure_ascii=False, indent=1)
        print(f'gravado {a.data}')

    if a.write or a.check:
        z = json.load(open(zpath, encoding='utf-8'))
        z_novo = novo_zenodo(z['description'], n)
        r = open(rpath, encoding='utf-8').read()
        r_novo = novo_readme(r, n)
        defasados = [p for p, velho, novo in (('.zenodo.json', z['description'], z_novo), ('README.md', r, r_novo))
                     if velho != novo]
        if a.write:
            if z_novo != z['description']:
                z['description'] = z_novo
                with open(zpath, 'w', encoding='utf-8') as f:
                    json.dump(z, f, ensure_ascii=False, indent=2)
                    f.write('\n')
            if r_novo != r:
                open(rpath, 'w', encoding='utf-8').write(r_novo)
            print('reescritos:', ', '.join(defasados) or 'nada (já estavam em dia)')
        elif defasados:
            # aviso no CI, sem barrar o deploy: o site já sai certo pelo shortcode
            for p in defasados:
                print(f'::warning file={p}::números do acervo defasados em {p}; '
                      'rodar scripts/numeros_acervo.py --write e, para o .zenodo.json, fazer release (docs/zenodo_dataset.md)')
        else:
            print('.zenodo.json e README.md em dia')

    if not (a.data or a.write or a.check):
        print(frase(n, 'md'))
        for x in n['ambitos']:
            print(f"  {x['ambito']}: {x['seminarios']} seminários, {milhar(x['artigos'])} artigos, {x['periodo']}")
        print(f"  ORCID: {n['orcid_pct']}% dos {milhar(n['autores'])} autores")


if __name__ == '__main__':
    main()
