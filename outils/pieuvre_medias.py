#!/usr/bin/env python3
"""Génère medias/pieuvre/index.html : la pieuvre de taille/, limitée aux médias de l'État,
avec des filtres pour activer ou désactiver chaque média. Lancé par generer.py (après taille_marque)."""
import json, re, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marque, sansprix

def fr(x, d=1):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')

def run(propre):
    t = (R/'taille/index.html').read_text(encoding='utf8')
    i = t.index('const TREE = ') + len('const TREE = ')
    j = t.index('];\nconst SOURCES') + 1
    tree = json.loads(t[i:j])
    par = {c[0]: c for c in tree[2]}
    pr = json.loads((R/'data/presse.json').read_text(encoding='utf8'))
    a23 = next(l for l in pr['par_annee'] if l['annee'] == '2023')
    types = [[x['type'], ''] for x in pr['types_2023'] if x['euros'] > 0]
    titres = [[propre(x['titre']), ''] for x in pr['top_2023'][:10]]
    presse = ['Presse aidée', f'Aides individuelles du ministère de la Culture, {a23["beneficiaires"]} bénéficiaires en 2023', [
        ['Types d’aide en 2023', '', types],
        ['Dix titres les plus aidés en 2023', 'Classés par montant d’aides', titres]]]
    arcom = None
    for g in par['Régulateurs'][2]:
        if g[0] == 'Médias et numérique':
            arcom = g[2][0]
    tutelle = ['Tutelle et régulation', 'Ministère de la Culture et Arcom', [
        ['Ministère de la Culture', 'Médias et industries culturelles (DGMIC), tutelle de l’audiovisuel public'], arcom]]
    media = ['Médias de l’État', '', [par['Audiovisuel public'], par['Médias européens'], presse, tutelle]]
    media = sansprix.arbre(media)
    # filtres : branches, puis organismes
    groupes = []
    for bi, b in enumerate(media[2]):
        groupes.append((b[0], [(c[0]) for c in (b[2] if len(b[2]) <= 12 else b[2])]))
    s = t[:i] + json.dumps(media, ensure_ascii=False, indent=1) + t[j:]
    s = s.replace("const GAUCHE=['Ministères','Haute administration','Justice','Collectivités et agences'];", "const GAUCHE=['Presse aidée','Tutelle et régulation'];")
    s = s.replace('/(l.length-1)', '/Math.max(1,l.length-1)')
    # sources : on garde les sources des médias et ajoute celle des aides à la presse
    s = s.replace('const SOURCES = [', 'const SOURCES = [\n ["' + pr['source']['titre'].replace('"', '\\"') + '","' + pr['source']['url'] + '"],', 1)
    # tête de page
    s = s.replace('<title>La taille de l’État · État tentaculaire</title>', '<title>La pieuvre des médias de l’État · État tentaculaire</title>')
    s = s.replace('og:url" content="https://etattentaculaire.lhumain.info/taille/">', 'og:url" content="https://etattentaculaire.lhumain.info/medias/pieuvre/">')
    old = marque.bloc('../') + marque.nav('../', 'taille') + marque.bouton_sources() + marque.bouton_theme()
    assert old in s, 'barre introuvable'
    s = s.replace(old, marque.bloc('../../') + marque.nav('../../', 'medias') + marque.bouton_sources() + marque.bouton_theme())
    s = s.replace('font-size="38" fill="#fff">L’État</text>', 'font-size="38" fill="#fff">Médias</text>').replace('font-size="17" fill="#fff">Pouvoir exécutif</text>', 'font-size="17" fill="#fff">de l’État</text>')
    s = s.replace('aria-label="Position dans l’organigramme"', 'aria-label="Position dans la pieuvre des médias"')
    # panneau de filtres
    chips = ''
    for bi, b in enumerate(media[2]):
        chips += f'<div class="fg"><button class="fb" data-p="{bi}" aria-pressed="true">{b[0]}</button><div class="fc">'
        for ci, c in enumerate(b[2]):
            if c[0] != 'Qui nomme ?': chips += f'<button data-p="{bi}.{ci}" aria-pressed="true">{c[0]}</button>'
        chips += '</div></div>'
    panneau = ('<div id="flt" hidden role="dialog" aria-label="Filtres"><div class="fh"><b>Médias affichés</b><button class="fx" aria-label="Fermer">×</button></div>'
               '<p>Active ou désactive chaque média pour ne garder que ceux que tu veux voir.</p>'
               '<div class="fa"><button id="ft">Tout afficher</button><button id="fn">Tout masquer</button></div>' + chips + '</div>')
    css = '''<style id="flt-css">
#flt{position:fixed;right:22px;bottom:70px;width:min(420px,calc(100vw - 24px));max-height:calc(100vh - 190px);overflow:auto;z-index:60;background:var(--carte);color:var(--ink);border:1px solid var(--ligne);border-radius:16px;padding:14px 16px 16px;box-shadow:0 18px 50px rgba(0,0,0,.28);font:14px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif}
#flt[hidden]{display:none}
#flt .fh{display:flex;justify-content:space-between;align-items:center;font-size:16px}
#flt .fx{border:0;background:var(--soft);color:var(--ink);width:30px;height:30px;border-radius:50%;font-size:20px;line-height:1;cursor:pointer}
#flt p{margin:6px 0 10px;color:var(--note);font-size:13px}
#flt button{font:600 13px Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer}
#flt .fa{display:flex;gap:8px;margin-bottom:12px}
#flt .fa button{border:1px solid var(--ligne);background:transparent;color:var(--gris);border-radius:999px;padding:6px 12px}
#flt .fg{padding:10px 0;border-top:1px solid var(--ligne2)}
#flt .fc{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
#flt .fc button,#flt .fb{border:1px solid var(--ligne);background:var(--soft);color:var(--tx);border-radius:999px;padding:6px 11px;text-align:left}
#flt .fb{font-size:14px;background:transparent;color:var(--ink);padding:7px 13px}
#flt button[aria-pressed=true]{background:var(--cor);border-color:var(--cor);color:#fff}
#flt button[aria-pressed=false]{opacity:.65;text-decoration:line-through}
#flt .fc button.mere{opacity:.5}
#flt .fg.off .fc{opacity:.4}
#bf{white-space:nowrap}
html[data-theme] #outils #bf{width:auto;height:42px;padding:0 16px;font-size:14px;color:var(--gris);background:none;border:0;border-right:1px solid var(--ligne);border-radius:0;margin:0}
html[data-theme] #outils #bf:hover{color:var(--ink)}
#bf i{font-style:normal;margin-left:6px;background:var(--cor);color:#fff;border-radius:999px;padding:1px 7px;font-size:11px}
@media(max-width:759px){#flt{right:12px;left:12px;width:auto;bottom:112px;max-height:calc(100vh - 260px)}}
</style>'''
    js = '''
/* Filtres : chaque nœud garde la liste complète de ses enfants (cc), c ne contient que les visibles */
tous.forEach(n=>{n.cc=n.c;n.off=false});
const flt=$('#flt'),pate=p=>p.split('.').reduce((n,i)=>n.cc[+i],R);
function applique(){
 tous.forEach(n=>{n.c=n.cc.filter(k=>!k.off);if(n.el){const b=n.el.querySelector('i');if(b)b.textContent=n.c.length}});
 flt.querySelectorAll('[data-p]').forEach(b=>{const n=pate(b.dataset.p),m=b.dataset.p.indexOf('.')<0&&!n.off&&n.cc.some(k=>k.off);b.setAttribute('aria-pressed',String(!n.off));b.classList.toggle('mere',m);if(b.dataset.p.indexOf('.')<0)b.closest('.fg').classList.toggle('off',n.off)});
 const off=tous.filter(n=>n!==R&&n.off).length,bf=$('#bf');bf.querySelector('i')?.remove();if(off){const i=document.createElement('i');i.textContent=off;bf.append(i)}
 tous.forEach(n=>{if(n!==R&&n.par!==R&&n.open&&n.off)n.open=false});
 if(courant.off||(courant.par&&courant.par.off))courant=R;
 va(courant)}
flt.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.id==='ft'||b.id==='fn'){tous.forEach(n=>{if(n!==R&&n.prof<=2)n.off=b.id==='fn'});applique();return}
 if(b.classList.contains('fx')){flt.hidden=true;return}
 const p=b.dataset.p;if(!p)return;const n=pate(p);n.off=!n.off;
 if(p.indexOf('.')<0&&!n.off)n.cc.forEach(k=>k.off=false);
 applique()});
$('#bf').onclick=()=>{flt.hidden=!flt.hidden};
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!flt.hidden){flt.hidden=true;e.stopPropagation()}},true);
'''
    k = s.index('taille();document.fonts.ready')
    s = s[:k] + js + s[k:]
    s = s.replace('<div id="outils"><button id="tout">', '<div id="outils"><button id="bf">Filtres</button><button id="tout">', 1)
    s = s.replace('</head>', css + '</head>', 1)
    s = s.replace('<div id="outils">', panneau + '<div id="outils">', 1)
    (R/'medias/pieuvre').mkdir(exist_ok=True)
    (R/'medias/pieuvre/index.html').write_text(s, encoding='utf8')
