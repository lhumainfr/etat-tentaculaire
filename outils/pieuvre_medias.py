#!/usr/bin/env python3
"""Génère medias/pieuvre/index.html : la pieuvre de taille/, limitée aux médias de l'État,
avec des filtres pour activer ou désactiver chaque média. Lancé par generer.py (après taille_marque)."""
import json, re, pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marque, sansprix, medias as pm, europe

def fr(x, d=1):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')

# familles masquées sur la page Médias : masquées ici aussi
INIT = "\ntry{const v=JSON.parse(sessionStorage.etFamilles||'0');if(v&&v.length===3&&v.includes(0)){v.forEach((x,i)=>R.cc[i].off=!x);applique()}}catch(e){}\n"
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
    presse = ['Médias subventionnés', 'Presse, radios et agence, par l’État ou la Commission européenne', [
        ['Ministère de la Culture', f'{a23["beneficiaires"]} bénéficiaires en 2023', [
            ['Types de subvention en 2023', '', types],
            ['Dix titres les plus subventionnés en 2023', 'Classés par montant reçu', titres]]],
        ['Commission européenne', f'Subventions de {europe.D["debut"]} à {europe.D["fin"]}', [[t, '', [list(europe.OBJET[x]) for x in l]] for t, l in europe.FAMILLES]],
        ['Agence France-Presse', 'Agence de presse', [['État', 'Missions d’intérêt général et abonnements'], ['Commission européenne', europe.OBJET['Agence France-Presse'][1]]]],
        ['Radios locales associatives', 'Fonds de soutien à l’expression radiophonique, plus de 750 radios']]]
    arcom = None
    for g in par['Régulateurs'][2]:
        if g[0] == 'Médias et numérique':
            arcom = g[2][0]
    tutelle = ['Tutelle et régulation', 'Ministère de la Culture et Arcom', [
        ['Ministère de la Culture', 'Médias et industries culturelles (DGMIC), tutelle de l’audiovisuel public'], arcom]]
    media = ['Médias de l’État', '', [par['Audiovisuel public'], par['Médias européens'], presse, tutelle]]
    media = sansprix.arbre(media)
    media[2][0][0] = 'Médias d’État'
    media[2][1][0] = 'Médias supranationaux'
    # filtres : branches, puis organismes
    groupes = []
    for bi, b in enumerate(media[2]):
        groupes.append((b[0], [(c[0]) for c in (b[2] if len(b[2]) <= 12 else b[2])]))
    s = t[:i] + json.dumps(media, ensure_ascii=False, indent=1) + t[j:]
    s = s.replace("const GAUCHE=['Ministères','Haute administration','Justice','Collectivités et agences'];", "const GAUCHE=['Médias subventionnés','Tutelle et régulation'];")
    s = s.replace('/(l.length-1)', '/Math.max(1,l.length-1)')
    # tête de page
    s = s.replace('<title>La taille de l’État · État tentaculaire</title>', '<title>La pieuvre des médias d’État · État tentaculaire</title>')
    s = s.replace('og:title" content="La taille de l’État · État tentaculaire"', 'og:title" content="La pieuvre des médias d’État · État tentaculaire"')
    s = s.replace('og:description" content="Organigramme interactif de l’État français en forme de pieuvre."', 'og:description" content="Organigramme interactif des médias d’État, supranationaux et subventionnés."')
    s = s.replace('og:url" content="https://etattentaculaire.lhumain.info/taille/">', 'og:url" content="https://etattentaculaire.lhumain.info/medias/pieuvre/">')
    for old, new in ((marque.barre('../', 'taille/'), marque.barre('../../', 'medias/pieuvre/')),
                     (marque.mini('../', 'taille/'), marque.mini('../../', 'medias/pieuvre/')),
                     (marque.menu('../', 'taille/'), marque.menu('../../', 'medias/pieuvre/'))):
        assert old in s, 'barre introuvable'
        s = s.replace(old, new)
    s = s.replace('font-size="38" fill="#fff">L’État</text>', 'font-size="38" fill="#fff">Médias</text>').replace('font-size="17" fill="#fff">Pouvoir exécutif</text>', 'font-size="17" fill="#fff">de l’État</text>')
    DT, DM = 'Organigramme interactif de l’État français en forme de pieuvre.', 'Organigramme interactif des médias d’État, supranationaux et subventionnés.'
    for old, new in ((marque.titre('La taille de l’État'), marque.titre('La pieuvre des médias d’État')), (marque.tete(DT, 'taille/'), marque.tete(DM, 'medias/pieuvre/')), ('<a href="../taille/liste/">Le lire en liste</a>', '<a href="../../taille/liste/">Le lire en liste</a>')):
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    assert marque.partage.meta('taille/') in s
    s = s.replace(marque.partage.meta('taille/'), marque.partage.meta('medias/pieuvre/'))
    s = s.replace(marque.hreflang('taille/'), marque.hreflang('medias/pieuvre/'))
    s = s.replace('aria-label="Position dans l’organigramme"', 'aria-label="Position dans la pieuvre des médias"')
    # panneau de filtres
    chips = ''
    for bi, b in enumerate(media[2][:3]):
        chips += f'<button class="fb" data-p="{bi}" aria-pressed="true"><span>{b[0]}</span><i aria-hidden="true"></i></button>'
    chips = '<div class="fl">' + chips + '</div>'
    panneau = ('<div id="flt" hidden role="dialog" aria-label="Filtres"><div class="fh"><b>Médias affichés</b><button class="fx" aria-label="Fermer">×</button></div>'
               '<p>La tutelle et la régulation restent toujours visibles.</p>' + chips + '</div>')
    fam = '<div id="fam" role="group" aria-label="Familles affichées">' + chips[len('<div class="fl">'):]
    css = '<style id="flt-css">' + pm.FB_CSS + '''
#fam{position:fixed;left:50%;transform:translateX(-50%);top:106px;z-index:20;display:flex;gap:10px}.bas #fam{top:74px}@media(max-width:999px){#fam{display:none}}@media(min-width:1000px){html[data-theme] #outils #bf{display:none!important}}

#flt{position:fixed;right:22px;bottom:calc(66px + var(--mini));width:min(340px,calc(100vw - 24px));max-height:calc(100vh - 190px);overflow:auto;z-index:60;background:var(--carte);color:var(--ink);border:1px solid var(--ligne);border-radius:16px;padding:14px 16px 16px;box-shadow:0 18px 50px rgba(0,0,0,.28);font:14px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif}
#flt[hidden]{display:none}
#flt .fh{display:flex;justify-content:space-between;align-items:center;font-size:16px}
#flt .fx{border:0;background:var(--soft);color:var(--ink);width:30px;height:30px;border-radius:50%;font-size:20px;line-height:1;cursor:pointer}
#flt p{margin:6px 0 10px;color:var(--note);font-size:13px}
#flt button{font:600 13px Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer}
#flt .fl{display:flex;flex-direction:column;gap:8px}
#flt .fl{gap:0;margin:0 -8px -6px}
#flt .fb{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:50px;padding:0 8px;border:0;border-radius:10px;background:none;color:var(--ink);font-size:16px;text-align:left}
#flt .fb+.fb{border-top:1px solid var(--ligne2);border-radius:0}
#flt .fb i{position:relative;width:46px;height:28px;border-radius:14px;background:var(--ligne);flex-shrink:0;transition:background .2s}
#flt .fb i::after{content:"";position:absolute;left:3px;top:3px;width:22px;height:22px;border-radius:50%;background:#fff;transition:transform .2s cubic-bezier(.2,.8,.2,1)}
#flt .fb[aria-pressed=true] i{background:var(--cor)}#flt .fb[aria-pressed=true] i::after{transform:translateX(18px)}
#flt .fb[aria-pressed=false] span{color:var(--note)}
#flt button:focus-visible{outline:3px solid var(--cor);outline-offset:-2px}
#bf{white-space:nowrap}
html[data-theme] #outils #bf{display:inline-flex;align-items:center;width:auto;height:42px;padding:0 16px;font-size:15px;font-weight:700;color:var(--ink);background:none;border:0;border-right:1px solid var(--ligne);border-radius:0;margin:0}
html[data-theme] #outils #bf:hover{color:var(--ink)}
#bf i{font-style:normal;margin-left:6px;background:var(--cor);color:#fff;border-radius:999px;padding:1px 7px;font-size:11px}
@media(max-width:759px){#flt{right:12px;left:12px;width:auto;bottom:calc(108px + var(--mini));max-height:calc(100vh - 260px)}}
</style>'''
    js = '''
/* Filtres : chaque nœud garde la liste complète de ses enfants (cc), c ne contient que les visibles */
tous.forEach(n=>{n.cc=n.c;n.off=false});
const flt=$('#flt'),pate=p=>p.split('.').reduce((n,i)=>n.cc[+i],R);
function applique(){
 tous.forEach(n=>{n.c=n.cc.filter(k=>!k.off);if(n.el){const b=n.el.querySelector('i');if(b)b.textContent=n.c.length}});
 document.querySelectorAll('.fb[data-p]').forEach(b=>b.setAttribute('aria-pressed',String(!pate(b.dataset.p).off)));
 const off=tous.filter(n=>n!==R&&n.off).length,bf=$('#bf');bf.querySelector('i')?.remove();if(off){const i=document.createElement('i');i.textContent=off;bf.append(i)}
 tous.forEach(n=>{if(n!==R&&n.par!==R&&n.open&&n.off)n.open=false});
 if(courant.off||(courant.par&&courant.par.off))courant=R;
 try{sessionStorage.etFamilles=JSON.stringify([0,1,2].map(i=>R.cc[i].off?0:1))}catch(e){}
 va(courant)}
const bascule=p=>{const n=pate(p);n.off=!n.off;applique()};
$('#fam').addEventListener('click',e=>{const b=e.target.closest('.fb');if(b)bascule(b.dataset.p)});
flt.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 if(b.classList.contains('fx')){flt.hidden=true;return}
 if(b.dataset.p)bascule(b.dataset.p)});
$('#bf').onclick=()=>{flt.hidden=!flt.hidden};
document.addEventListener('pointerdown',e=>{if(!flt.hidden&&!e.target.closest('#flt,#bf'))flt.hidden=true},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!flt.hidden)flt.hidden=true},true);
'''
    k = s.index('taille();document.fonts.ready')
    s = s[:k] + js + s[k:]
    fin = s.index('requestAnimationFrame(boucle);', k) + 30
    s = s[:fin] + INIT + s[fin:]
    s = s.replace('+14),b:74', '+(innerWidth>=1000?74:14)),b:74')
    s = s.replace('<div id="outils"><button id="tout">', '<div id="outils"><button id="bf">Filtres</button><button id="tout">', 1)
    s = s.replace('</head>', css + '</head>', 1)
    s = s.replace('<div id="outils">', fam + panneau + '<div id="outils">', 1)
    (R/'medias/pieuvre').mkdir(exist_ok=True)
    (R/'medias/pieuvre/index.html').write_text(s, encoding='utf8')
