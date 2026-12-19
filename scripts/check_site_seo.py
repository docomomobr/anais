#!/usr/bin/env python3
"""Checa o site gerado (site/public) contra os defeitos de SEO corrigidos em 15/12/2026.

Roda no CI depois do build do Hugo e falha (código 1) se algum defeito voltar:

1. Palavras-chave PT: em cada artigo com palavras-chave PT no banco, as metas
   `citation_keywords` têm de ser as PT (o defeito era a lista EN sobrescrever a PT).
2. Links de termo e autor: todo link de página de artigo para /palavras-chave/,
   /keywords/, /palabras-clave/ ou /autores/ tem de apontar para página existente.
3. Páginas de palavra-chave: cada página de termo tem `noindex, follow` e nenhuma
   está no sitemap (só as três listagens gerais podem estar).
4. Home: tem `h1` e nenhuma imagem com `alt` vazio.

Uso:
    python3 scripts/check_site_seo.py                       # site/public + anais.db
    python3 scripts/check_site_seo.py --public /tmp/pub --db anais.db
"""
import argparse
import glob
import html
import json
import os
import re
import sqlite3
import sys
from collections import Counter
from urllib.parse import unquote, urlparse

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
TAXONOMIAS = ('palavras-chave', 'keywords', 'palabras-clave')
AMBITOS = ('brasil', 'sul', 'se', 'nne', 'internacional')
MAX_EXEMPLOS = 10


def ler(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def e_alias(h):
    return 'http-equiv=refresh' in h or 'http-equiv="refresh"' in h


def termos(valor):
    """Lista de palavras-chave do banco (JSON ou texto) -> conjunto normalizado."""
    if not valor:
        return set()
    try:
        lista = json.loads(valor)
        if not isinstance(lista, list):
            lista = [str(lista)]
    except (ValueError, TypeError):
        lista = [valor]
    return normalizar(lista)


def normalizar(lista):
    return {t.strip().lower() for s in lista for t in re.split(r'[;,]', s) if t.strip()}


def checar_palavras_chave(public, db):
    con = sqlite3.connect(db)
    pt = {i: termos(k) for i, k in con.execute('select id, keywords from articles')}
    con.close()
    erros, conferidos = [], 0
    for f in glob.glob(os.path.join(public, '*', '*', '*', 'index.html')):
        aid = os.path.basename(os.path.dirname(f))
        if not pt.get(aid):
            continue
        h = ler(f)
        if e_alias(h):
            continue
        metas = re.findall(r'name="?citation_keywords"? content="?([^">]*)', h)
        conferidos += 1
        if normalizar(html.unescape(m) for m in metas) != pt[aid]:
            erros.append(aid)
    return conferidos, erros


def checar_links(public):
    padrao = re.compile(r'href="?(/(?:%s|autores)/[^" >]*)' % '|'.join(TAXONOMIAS))
    quebrados, paginas = {}, 0
    for amb in AMBITOS:
        for f in glob.glob(os.path.join(public, amb, '*', '*', 'index.html')):
            h = ler(f)
            if e_alias(h) or 'citation_title' not in h:
                continue
            paginas += 1
            for u in padrao.findall(h):
                destino = os.path.join(public, unquote(urlparse(u).path).strip('/'), 'index.html')
                if not os.path.isfile(destino):
                    quebrados.setdefault(u, os.path.relpath(f, public))
    return paginas, quebrados


def checar_taxonomias(public):
    sem_noindex, total = [], 0
    for tax in TAXONOMIAS:
        for f in glob.glob(os.path.join(public, tax, '**', 'index.html'), recursive=True):
            rel = os.path.relpath(f, public)
            if rel == os.path.join(tax, 'index.html'):
                continue  # listagem geral: fica indexável
            h = ler(f)
            if e_alias(h):
                continue
            total += 1
            if not re.search(r'name="?robots"? content="?noindex, ?follow', h):
                sem_noindex.append(rel)
    sitemap = ler(os.path.join(public, 'sitemap.xml'))
    no_sitemap = [u for u in re.findall(r'<loc>([^<]*)</loc>', sitemap)
                  if urlparse(u).path.strip('/').split('/')[0] in TAXONOMIAS
                  and urlparse(u).path.strip('/') not in TAXONOMIAS]
    return total, sem_noindex, no_sitemap


def checar_home(public):
    h = ler(os.path.join(public, 'index.html'))
    problemas = []
    if not re.search(r'<h1[ >]', h):
        problemas.append('home sem <h1>')
    vazios = len(re.findall(r'<img(?![^>]*\balt="?[^" >])[^>]*>', h))
    if vazios:
        problemas.append(f'home com {vazios} imagem(ns) sem alt ou com alt vazio')
    return problemas


def checar_sitemap(public):
    """Sitemap sem termo de autor e sem lastmod uniforme (mtime do build)."""
    sitemap = ler(os.path.join(public, 'sitemap.xml'))
    urls = re.findall(r'<loc>([^<]*)</loc>', sitemap)
    problemas = []
    autores = [u for u in urls
               if urlparse(u).path.strip('/').startswith('autores/')
               and urlparse(u).path.strip('/') != 'autores']
    if autores:
        problemas.append(
            f'{len(autores)} páginas de termo de autor no sitemap, ex.: {autores[:MAX_EXEMPLOS]}')
    lastmods = [m.group(1) for m in
                re.finditer(r'<lastmod>([^<]+)</lastmod>', sitemap)]
    if not lastmods:
        problemas.append('sitemap sem nenhum lastmod')
    else:
        valor, n = Counter(lastmods).most_common(1)[0]
        if n > len(urls) * 0.5:
            problemas.append(
                f'lastmod uniforme: {n} de {len(urls)} URLs com {valor} (mtime do build?)')
    return len(urls), len(lastmods), problemas


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--public', default=os.path.join(REPO, 'site', 'public'))
    ap.add_argument('--db', default=os.path.join(REPO, 'anais.db'))
    a = ap.parse_args()

    falhas = []

    conferidos, erros = checar_palavras_chave(a.public, a.db)
    print(f'[1] palavras-chave PT: {conferidos} artigos conferidos, {len(erros)} com lista errada')
    if erros:
        falhas.append(f'palavras-chave PT erradas em {len(erros)} artigos: {erros[:MAX_EXEMPLOS]}')
    if conferidos == 0:
        falhas.append('nenhum artigo com palavras-chave PT conferido (build vazio ou banco errado?)')

    paginas, quebrados = checar_links(a.public)
    print(f'[2] links de termo/autor: {paginas} páginas de artigo, {len(quebrados)} destinos inexistentes')
    if quebrados:
        ex = list(quebrados.items())[:MAX_EXEMPLOS]
        falhas.append(f'{len(quebrados)} links de termo/autor quebrados, ex.: {ex}')

    total, sem_noindex, no_sitemap = checar_taxonomias(a.public)
    print(f'[3] páginas de palavra-chave: {total}, sem noindex: {len(sem_noindex)}, no sitemap: {len(no_sitemap)}')
    if sem_noindex:
        falhas.append(f'{len(sem_noindex)} páginas de palavra-chave sem noindex: {sem_noindex[:MAX_EXEMPLOS]}')
    if no_sitemap:
        falhas.append(f'{len(no_sitemap)} páginas de palavra-chave no sitemap: {no_sitemap[:MAX_EXEMPLOS]}')

    home = checar_home(a.public)
    print(f'[4] home: {"ok" if not home else "; ".join(home)}')
    falhas += home

    n_urls, n_lastmod, problemas = checar_sitemap(a.public)
    print(f'[5] sitemap: {n_urls} URLs, {n_lastmod} com lastmod'
          f'{(" — " + "; ".join(problemas)) if problemas else " — ok"}')
    falhas += problemas

    if falhas:
        print('\nFALHOU:')
        for f in falhas:
            print(' -', f)
        sys.exit(1)
    print('\nok')


if __name__ == '__main__':
    main()
