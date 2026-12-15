#!/usr/bin/env python3
"""Lista candidatos a correção nas palavras-chave (PT/EN/ES) do anais.db para revisão humana.

Só LÊ o banco; grava um TSV com um candidato por linha, para o Danilo revisar antes de
qualquer alteração. Detecta pontuação sobrando, aspas em volta de termo, parêntese
partido, anotação de revisão deixada no campo, termo só com ano, e termo com vírgula
interna (lista separada por vírgula não quebrada, ou quebra de linha do PDF).

Colunas: tipo | id | campo | termo_atual | proposta | categoria | observacao
- tipo: `termo` (altera um termo da lista) ou `lista_inteira` (altera a lista do artigo).
- proposta: troca do termo; `A | B` = dividir em A e B; `MANTER` = revisado, fica como está;
  `REMOVER` = tirar o termo; `a definir` = precisa da fonte.

Uso: python3 scripts/checar_keywords.py [--out revisao/keywords-candidatos-261215.tsv] [--html revisao/keywords-revisao-261215.html]
     python3 scripts/checar_keywords.py --aplicar revisao/keywords-candidatos-261215.tsv
"""
import argparse
import json
import os
import re
import sqlite3
import sys

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CAMPOS = ('keywords', 'keywords_en', 'keywords_es')

# Conjunto de propostas que não saem de regra mecânica: conferidas contra a fonte
# (fontes_plumber) ou nome/lugar de forma que se mantém. Chave: (campo, termo).
MANUAIS = {
    # --- PT: vírgula que é quebra de linha do PDF (juntar) ou lista (dividir) ---
    ('keywords', 'Laboratório da, Febre Amarela'): 'Laboratório da Febre Amarela',
    ('keywords', 'Museu da Cidade, de Brasília'): 'Museu da Cidade de Brasília',
    ('keywords', 'Jaime, Lerner'): 'Jaime Lerner',
    ('keywords', 'João Filgueiras, Lima'): 'João Filgueiras Lima',
    ('keywords', 'conservação, ção da arquitetura'): 'conservação da arquitetura',
    ('keywords', 'Mausoléu Castelo, Branco'): 'Mausoléu Castelo Branco',
    ('keywords', 'Sítio Roberto, Burle Marx'): 'Sítio Roberto Burle Marx',
    ('keywords', 'Pré-fabricação e, Madeira'): 'Pré-fabricação e Madeira',
    ('keywords', 'análises, cartográficas'): 'análises cartográficas',
    ('keywords', 'Edifício Nossa Senhora da, Ponte'): 'Edifício Nossa Senhora da Ponte',
    ('keywords', 'São Luís, Braga Diniz'): 'São Luís | Braga Diniz',
    ('keywords', 'Sanovicz, Abrahão Velvu, 1934 – 1999'): 'MANTER',
    ('keywords', 'São Vicente, SP'): 'MANTER',
    ('keywords', 'Arquitetura Moderna – São Paulo, SP, Brasil'): 'MANTER',
    ('keywords', 'Candia, Salvador'): 'MANTER',
    ('keywords', 'Gasperini, Gian Carlo'): 'MANTER',
    # --- EN ---
    ('keywords_en', 'Juscelino, Kubitschek'): 'Juscelino Kubitschek',
    ('keywords_en', 'Instituto, Moreira Salles'): 'Instituto Moreira Salles',
    ('keywords_en', 'Olavo Redig, de Campos'): 'Olavo Redig de Campos',
    ('keywords_en', 'Museum of the City, of Brasília'): 'Museum of the City of Brasília',
    ('keywords_en', 'Natal, RN'): 'MANTER',
    ('keywords_en', 'São Vicente, SP'): 'MANTER',
    ('keywords_en', 'Modern Architecture – São Paulo, SP, Brazil'): 'MANTER',
    ('keywords_en', 'Candia, Salvador'): 'MANTER',
    ('keywords_en', 'Gasperini, Gian Carlo'): 'MANTER',
    ('keywords_en', '“Evocative”reconstruction'): 'Evocative reconstruction',
    ('keywords_en', '“Brutalismo Paulista” movement'): 'Brutalismo Paulista movement',
    ('keywords_en', 'Zélia Maia Nobre, Maceió-AL'): 'Zélia Maia Nobre | Maceió-AL',
    ('keywords_en', 'Modern Architecture, Fortaleza'): 'Modern Architecture | Fortaleza',
    ('keywords_en', 'Paulo Mendes da Rocha, Maringá, BANESPA, banking architecture'):
        'Paulo Mendes da Rocha em Maringá | BANESPA | banking architecture',
    # --- ES ---
    ('keywords_es', 'São Vicente, SP'): 'MANTER',
    # --- pontuação que não é só ponta ---
    ('keywords', '– Brasil'): 'REMOVER',   # fragmento de 'Arquitetura Contemporânea – Brasil'
    ('keywords', '1959'): 'MANTER',        # consta no original (sdbr08-028)
    ('keywords_en', '1959'): 'MANTER',
    ('keywords_en', '1960-1970’s years'): 'MANTER',
    # --- aspas, parêntese e nota ---
    ('keywords', 'Museologia. (tirar uma palavra)'): 'Museologia',
    ('keywords', '“Edifício A Tarde”'): 'Edifício A Tarde',
    ('keywords', '“Grupo do Paraná”'): 'Grupo do Paraná',
    ('keywords', '“poética da economia”'): 'poética da economia',
    ('keywords', '‘Coração da cidade’'): 'Coração da cidade',
    ('keywords', '(arquitetura moderna'): 'arquitetura moderna',
    ('keywords', 'Bienal de São Paulo)'): 'Bienal de São Paulo',
    ('keywords_en', '“Paraná Team”'): 'Paraná Team',
    ('keywords_en', '“Protomodernismo”'): 'Protomodernismo',
    ('keywords_en', '“New School”'): 'New School',
    ('keywords_en', "'Sistema Básico'"): 'Sistema Básico',
    ('keywords_en', '“poética da economia”'): 'poética da economia',
    ('keywords_en', '‘Heart of the city’'): 'Heart of the city',
    ('keywords_en', '“São Paulo School of Architecture”'): 'São Paulo School of Architecture',
    ('keywords_en', '“brasility”'): 'brasility',
    ('keywords_en', '(regional identity'): 'regional identity',
    ('keywords_en', 'modern brazilian architecture)'): 'modern brazilian architecture',
}

# Artigos em que a lista inteira saiu mal segmentada (uma frase partida em palavras).
# (id, campo) -> proposta; conferidos contra a fonte.
LISTAS = {
    ('sdbr11-021', 'keywords'): 'Arquitetura Moderna (CE) | Fortaleza | Sérgio Bernardes | Flexibilidade',
    ('sdbr11-021', 'keywords_en'): 'Modern Architecture (CE) | Fortaleza | Sérgio Bernardes | Flexibility',
    ('sdbr06-009', 'keywords'): 'Arquitetura Moderna',
    ('sdbr06-009', 'keywords_en'): 'Modern Architecture',
    ('sdsul02-020', 'keywords'): 'Arquitetura Moderna | planos',
    ('sdsp08-030', 'keywords'): 'Arquitetura Moderna | Deambular',
    ('sdsp08-030', 'keywords_en'): 'Modern Architecture | Walkability',
    ('sdbr11-061', 'keywords'): 'Arquitetura Moderna | Reuso de Interior',
    ('sdbr11-061', 'keywords_en'): 'Modern Architecture | Re-use | Interior Design',
}

ASPAS = '“”"\'‘’'
PONTA = ' \t,;:–—-'
COMENTARIO = {
    ('keywords', '– Brasil'): 'fragmento de "Arquitetura Contemporânea – Brasil" (ver fonte); conferir',
    ('keywords', '1959'): 'consta como palavra-chave no original (sdbr08-028)',
    ('keywords_en', '1959'): 'consta como palavra-chave no original (sdbr08-028)',
    ('keywords_en', '1960-1970’s years'): 'consta como palavra-chave no original (sdbr10-031)',
    ('keywords', 'Museologia. (tirar uma palavra)'): 'bilhete da revisão dentro do campo; termo base provável',
    ('keywords_en', '“Evocative”reconstruction'): 'falta espaço após a aspa (fonte)',
    ('keywords_en', 'Zélia Maia Nobre, Maceió-AL'): 'conferir com a fonte: PT tem Zélia Maia Nobre e Maceió separados',
    ('keywords_en', 'Modern Architecture, Fortaleza'): 'conferir: PT traz "Arquitetura Modernista Fortaleza"',
    ('keywords_en', 'Paulo Mendes da Rocha, Maringá, BANESPA, banking architecture'):
        'conferir: PT traz "Paulo Mendes da Rocha em Maringá"; provável termo composto',
    ('keywords', 'São Luís, Braga Diniz'): 'EN tem os dois separados (São Luís | Braga Diniz)',
}


def ler_lista(valor):
    if not valor:
        return []
    try:
        x = json.loads(valor)
        return x if isinstance(x, list) else [str(x)]
    except (ValueError, TypeError):
        return [s.strip() for s in str(valor).split(';') if s.strip()]


def categoria(s):
    if s in ('1959',) or re.fullmatch(r'\(?\d{4}\)?|\d{4}[-–]\d{4}.*', s):
        return 'ano'
    if 'tirar' in s.lower():
        return 'anotacao'
    if re.match(r'^[,;:–—\-]', s):
        return 'ponta'
    if s and s[0] in ASPAS:
        return 'aspas'
    if (s.startswith('(') and ')' not in s) or (s.endswith(')') and '(' not in s):
        return 'parentese'
    if s == '(CE)':
        return 'so_uf'
    if ', ' in s:
        return 'virgula'
    return None


def proposta(campo, s, cat):
    if (campo, s) in MANUAIS:
        return MANUAIS[(campo, s)]
    if cat in ('ponta', 'parentese'):
        t = s.strip(PONTA + '()').strip()
        return t or 'REMOVER'
    if cat == 'aspas':
        t = s.strip(ASPAS).strip()
        return t or 'REMOVER'
    if cat == 'virgula':
        return ' | '.join(p.strip().rstrip('.') for p in s.split(', ') if p.strip())
    if cat == 'so_uf':
        return 'REMOVER'
    if cat == 'ano':
        return 'MANTER'
    return 'a definir'


HTML = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Revisão de palavras-chave — anais</title>
<style>
body{font-family:system-ui,sans-serif;margin:24px;max-width:1100px;color:#222}
h1{font-size:1.4em} .sub{color:#555}
.toolbar{position:sticky;top:0;background:#fff;padding:10px 0;border-bottom:1px solid #ccc;z-index:2;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
button{padding:6px 10px;border:1px solid #bbb;border-radius:5px;background:#f7f7f7;cursor:pointer;font-size:14px}
button.primary{background:#1a73e8;color:#fff;border-color:#1a73e8}
button.aprovar.sel{background:#1e8e3e;color:#fff;border-color:#1e8e3e}
button.rejeitar.sel{background:#c5221f;color:#fff;border-color:#c5221f}
.row{border:1px solid #ddd;border-radius:6px;padding:10px 12px;margin:8px 0}
.row.pendente{border-left:4px solid #f9ab00}
.row.decidida{opacity:.75}
.meta{font-size:12px;color:#555;margin-bottom:4px}
.atual{background:#fce8e6;padding:2px 5px;border-radius:3px}
.prop{background:#e6f4ea;padding:2px 5px;border-radius:3px}
.obs{font-size:13px;color:#8a4b00;margin-top:4px}
.seta{font-weight:bold;margin:0 6px}
textarea{width:100%;height:150px;font-family:monospace;font-size:12px}
[hidden]{display:none}
</style></head><body>
<h1>Revisão de palavras-chave — anais.docomomobrasil.com</h1>
<p class="sub">Para cada linha: clique em <b>Aprovar</b> (aceita a proposta), <b>Rejeitar</b> (fica como está) ou <b>Editar</b> (corrija o texto e salve). As linhas amarelas pedem mais atenção. Ao terminar, clique em <b>Baixar decisões</b>.</p>
<div class="toolbar">
<span id="contador"></span>
<button onclick="aprovarSimples()">Aprovar propostas simples (sem vírgula)</button>
<button onclick="mostrar('todas')">Todas</button>
<button onclick="mostrar('pendentes')">Pendentes</button>
<button onclick="mostrar('atencao')">Só atenção</button>
<button class="primary" onclick="baixar()">Baixar decisões (.json)</button>
<button onclick="document.getElementById('saida').hidden=!document.getElementById('saida').hidden">Mostrar JSON</button>
</div>
<div id="lista"></div>
<hr><textarea id="saida" hidden readonly></textarea>
<script>
const ROWS = __ROWS__;
let estado = JSON.parse(localStorage.getItem('kw-revisao-20261215')||'{}');
function atencao(r){ return [r.proposta].some(p=>p==='a definir'||p==='REMOVER') || (r.observacao||'').toLowerCase().includes('conferir') || r.categoria==='lista_mal_segmentada' || r.categoria==='anotacao'; }
function render(filtro){
  const lista=document.getElementById('lista'); lista.innerHTML='';
  const idx=ROWS.map((r,i)=>({r,i})).filter(({r})=> filtro==='todas' || (filtro==='pendentes' && !estado[i]) || (filtro==='atencao' && atencao(r)));
  for(const {r,i} of idx){
    const d=estado[i]||{};
    const div=document.createElement('div');
    div.className='row '+(estado[i]?'decidida':'pendente');
    div.innerHTML=`<div class="meta">${r.tipo} · <b>${r.id}</b> · ${r.campo} · ${r.categoria}</div>
      <div><span class="atual">${esc(r.termo_atual)}</span><span class="seta">→</span><span class="prop" id="prop-${i}">${esc(d.proposta ?? r.proposta)}</span></div>
      ${r.observacao?`<div class="obs">${esc(r.observacao)}</div>`:''}
      <div style="margin-top:6px;display:flex;gap:6px;flex-wrap:wrap">
        <button class="aprovar ${d.decisao==='aprovar'?'sel':''}" onclick="decidir(${i},'aprovar')">Aprovar</button>
        <button class="rejeitar ${d.decisao==='rejeitar'?'sel':''}" onclick="decidir(${i},'rejeitar')">Rejeitar (fica como está)</button>
        <button onclick="editar(${i})">Editar</button>
      </div>
      <input id="edit-${i}" hidden style="width:100%;margin-top:6px" value="${esc(d.proposta ?? r.proposta)}">
    `;
    lista.appendChild(div);
  }
  atualizarContador();
}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
function decidir(i,dec){ estado[i]=Object.assign({},estado[i],{decisao:dec, proposta:(estado[i]&&estado[i].proposta)||ROWS[i].proposta}); salvar(); render(FILTRO); }
function editar(i){ const inp=document.getElementById('edit-'+i); inp.hidden=false; inp.focus(); inp.onkeydown=e=>{ if(e.key==='Enter'){ estado[i]={decisao:'editar',proposta:inp.value}; salvar(); render(FILTRO);} }; }
function aprovarSimples(){ ROWS.forEach((r,i)=>{ if(estado[i]) return; if(['ponta','aspas','parentese','ano'].includes(r.categoria) && r.proposta!=='REMOVER'){ estado[i]={decisao:'aprovar',proposta:r.proposta}; } }); salvar(); render(FILTRO); }
function salvar(){ localStorage.setItem('kw-revisao-20261215', JSON.stringify(estado)); atualizarContador(); }
function atualizarContador(){ const n=ROWS.length, d=Object.keys(estado).length; document.getElementById('contador').textContent=`${d} de ${n} decididas`; }
function baixar(){ const out=ROWS.map((r,i)=>({tipo:r.tipo,id:r.id,campo:r.campo,termo_atual:r.termo_atual,proposta_original:r.proposta,decisao:(estado[i]||{}).decisao||'pendente',proposta_final:(estado[i]||{}).proposta||r.proposta,observacao:r.observacao})); const txt=JSON.stringify(out,null,1); document.getElementById('saida').value=txt; const a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([txt],{type:'application/json'})); a.download='decisoes-keywords-261215.json'; a.click(); }
let FILTRO='todas'; const mostrar=f=>{FILTRO=f;render(f)};
render('todas');
</script></body></html>"""


def gerar_html(linhas_tsv, out):
    rows = []
    for l in linhas_tsv:
        tipo, aid, campo, atual, prop, cat, obs = (l.split('\t') + [''] * 7)[:7]
        rows.append({'tipo': tipo, 'id': aid, 'campo': campo, 'termo_atual': atual,
                     'proposta': prop, 'categoria': cat, 'observacao': obs})
    dados = json.dumps(rows, ensure_ascii=False).replace('</', '<\\/')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(HTML.replace('__ROWS__', dados))


def aplicar(tsv, db):
    """Aplica no banco as propostas do TSV revisado (linhas MANTER ficam como estão)."""
    import collections, csv
    con = sqlite3.connect(db)
    grupos = collections.OrderedDict()
    with open(tsv, encoding='utf-8') as f:
        for row in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if row['proposta'].strip() == 'MANTER':
                continue
            grupos.setdefault((row['id'], row['campo']), []).append(row)
    alterados = 0
    for (aid, campo), rows in grupos.items():
        valor = con.execute(f'select {campo} from articles where id = ?', (aid,)).fetchone()
        if not valor:
            sys.exit(f'artigo {aid} não encontrado')
        lista = ler_lista(valor[0])
        nova = list(lista)
        lista_inteira = [r for r in rows if r['tipo'] == 'lista_inteira']
        if lista_inteira:
            nova = [x.strip() for x in lista_inteira[0]['proposta'].split(' | ') if x.strip()]
        else:
            for r in rows:
                atual, prop = r['termo_atual'], r['proposta'].strip()
                if atual not in nova:
                    sys.exit(f'{aid}/{campo}: termo não encontrado: {atual!r}')
                i = nova.index(atual)
                if prop == 'REMOVER':
                    del nova[i]
                elif ' | ' in prop:
                    partes = [x.strip() for x in prop.split(' | ') if x.strip()]
                    nova[i:i + 1] = partes
                else:
                    nova[i] = prop
        # deduplica preservando ordem (sem diferenciar caixa/acentuação já normalizada)
        vistas, final = set(), []
        for x in nova:
            k = x.strip().lower()
            if k and k not in vistas:
                vistas.add(k); final.append(x.strip())
        con.execute(f'update articles set {campo} = ? where id = ?',
                    (json.dumps(final, ensure_ascii=False), aid))
        alterados += 1
    con.commit()
    con.close()
    print(f'{alterados} artigos/campos atualizados em {db}')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--db', default=os.path.join(REPO, 'anais.db'))
    ap.add_argument('--out', default=os.path.join(REPO, 'revisao', 'keywords-candidatos-261215.tsv'))
    ap.add_argument('--html', default=os.path.join(REPO, 'revisao', 'keywords-revisao-261215.html'))
    ap.add_argument('--aplicar', metavar='TSV', help='aplica as propostas do TSV revisado (exceto MANTER) no banco')
    a = ap.parse_args()

    if a.aplicar:
        aplicar(a.aplicar, a.db)
        return

    con = sqlite3.connect(a.db)
    linhas = ['tipo\tid\tcampo\ttermo_atual\tproposta\tcategoria\tobservacao']
    n_termos = 0
    for campo in CAMPOS:
        for aid, valor in con.execute(f'select id, {campo} from articles where {campo} is not null and {campo} != ""'):
            lista = [x.strip() if isinstance(x, str) else x for x in ler_lista(valor)]
            if (aid, campo) in LISTAS:
                prop = LISTAS[(aid, campo)]
                linhas.append(f'lista_inteira\t{aid}\t{campo}\t{" | ".join(lista)}\t{prop}\tlista_mal_segmentada\tconferida na fonte (PDF)')
                continue
            for s in lista:
                if not isinstance(s, str):
                    continue
                cat = categoria(s)
                if not cat:
                    continue
                prop = proposta(campo, s, cat)
                obs = COMENTARIO.get((campo, s), '')
                if prop not in ('MANTER', 'REMOVER', 'a definir'):
                    # proposta repetiria outro termo do artigo?
                    novos = [p.strip() for p in prop.split(' | ')] if ' | ' in prop else [prop]
                    existentes = {x.lower() for x in lista if isinstance(x, str) and x != s}
                    if any(n.lower() in existentes for n in novos):
                        obs = (obs + '; ' if obs else '') + 'ficaria duplicado com outro termo do artigo (deduplicar)'
                linhas.append(f'termo\t{aid}\t{campo}\t{s}\t{prop}\t{cat}\t{obs}')
                n_termos += 1
    con.close()
    with open(a.out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(linhas) + '\n')
    if a.html:
        gerar_html(linhas[1:], a.html)
        print(f'HTML de revisão -> {a.html}')
    print(f'{len(linhas) - 1} linhas ({n_termos} de termos + {len(LISTAS)} listas inteiras) -> {a.out}')


if __name__ == '__main__':
    main()
