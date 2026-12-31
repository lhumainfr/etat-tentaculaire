#!/usr/bin/env python3
"""Met en forme taille/index.html (l'organigramme, écrit à la main) comme les autres pages : même barre du haut
(marque, onglets, bouton de thème, vague), thèmes, écran d'intro, fenêtre Sources avec croix.
Idempotent. Lancé par generer.py."""
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marque
P = pathlib.Path(__file__).resolve().parent.parent/'taille/index.html'
h = P.read_text(encoding='utf8')

CSS_LOCAL = '''
/* Barre du haut : même principe que les autres pages (marque à gauche, onglets à droite, thème, vague dessous) */
html[data-theme] header{position:fixed;left:0;right:0;top:0;z-index:40;display:flex;flex-wrap:wrap;align-items:center;gap:14px;padding:12px 22px 0;background:var(--fond);border:0;pointer-events:none}
header .marque,header .onglets,header .theme-btn{pointer-events:auto}
header .onglets{margin-left:auto}header .theme-btn{flex-shrink:0}
header .vague{flex:0 0 100%;margin-top:2px;margin-bottom:-6px;pointer-events:none}
header a.marque-titre{display:block;line-height:1.05;color:var(--ink)}header .marque-pub a.lh{display:inline;line-height:normal;color:var(--ink)}
header .soc-btn{display:inline-flex;line-height:normal;color:var(--gris)}header .soc-btn svg{width:11px;height:11px}header .marque-ico svg{width:100%;height:100%}
header .marque-titre:hover{text-decoration:none}
html[data-theme] .n.p i,html[data-theme] #outils button:hover{background:var(--soft)}
html[data-theme] #fil,html[data-theme] #outils,html[data-theme] dialog{background:var(--carte)}
html[data-theme] dialog li{border-top-color:var(--ligne2)}
html[data-theme] .n.o,html[data-theme] dialog button{color:var(--fond)}html[data-theme] .n.o span{color:var(--fond);opacity:.8}html[data-theme] .n.o i{background:var(--soft);color:var(--ink)}
html[data-theme] #fil button+button::before{color:var(--note)}
/* Sources : dans la barre d'outils du bas, discret */
html[data-theme] #outils #bs{width:auto;height:42px;padding:0 16px;font-size:14px;color:var(--gris);background:none;border:0;border-right:1px solid var(--ligne);border-radius:0;margin:0}
html[data-theme] #outils #bs:hover{color:var(--ink)}
/* Fenêtre Sources : croix en haut à droite */
html[data-theme] dialog .dh{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:6px}html[data-theme] dialog .dh h2{margin:0}
html[data-theme] dialog button.dx{width:36px;height:36px;padding:0;border-radius:11px;flex-shrink:0;display:grid;place-items:center;background:var(--soft);color:var(--ink);border:1px solid var(--ligne)}
html[data-theme] dialog button.dx:hover{border-color:var(--cor)}html[data-theme] dialog ul{margin-bottom:0}
@media(max-width:1020px){header .marque-sub{display:none}header .onglets a,header .onglets .off{padding:9px 11px}}
@media(max-width:759px){html[data-theme] header{padding:10px 12px 0;gap:8px}header .onglets{order:3;margin-left:0}header .theme-btn{margin-left:auto}}
'''
css = '<style id="marque-css">'+marque.VARS+marque.CSS+CSS_LOCAL+'</style>'
h = re.sub(r'<style id="marque-css">.*?</style>', '', h, flags=re.S)
h = h.replace('</head>', css+'</head>', 1)

# 1. Barre du haut : marque + onglets + thème + vague
barre = marque.bloc('../')+marque.nav('../','taille')+marque.bouton_theme()+'<div class="vague" aria-hidden="true"></div>'
h = re.sub(r'<header>.*?</header>', lambda m: '<header>'+barre+'</header>', h, count=1, flags=re.S)

# 2. Sources : bouton déplacé dans la barre d'outils du bas (il n'est plus dans la barre du haut)
h = re.sub(r'<button id="bs">Sources</button>', '', h)
h = re.sub(r'(<div id="outils">)(?:<button id="bs">Sources</button>)?', r'\1<button id="bs">Sources</button>', h, count=1)
# anciens boutons de thème de la barre d'outils
h = re.sub(r'<button type="button" class="theme-btn"[^>]*id="th".*?</button>', '', h, flags=re.S)

# 3. Fenêtre Sources : croix, plus de bouton « Fermer » en bas, clic en dehors
X = '<button type="button" class="dx" aria-label="Fermer"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg></button>'
if 'class="dh"' not in h:
    h = h.replace('<dialog id="src"><h2>Sources</h2>', '<dialog id="src"><div class="dh"><h2>Sources</h2>'+X+'</div>', 1)
h = h.replace('</ul><button>Fermer</button></dialog>', '</ul></dialog>', 1)

# 4. Thème, bascule, intro, clic hors fenêtre
h = re.sub(r'<script id="theme-head">.*?</script>', '', h, flags=re.S)
h = h.replace('<head>', '<head>'+marque.HEAD_JS.replace('<script>','<script id="theme-head">',1), 1)
h = h.replace('<html lang="fr">','<html lang="fr" data-theme="clair">',1)
for ident in ('toggle','splash','srcx'):
    h = re.sub(r'<script id="%s">.*?</script>' % ident, '', h, flags=re.S)
extra = ('<script id="srcx">(function(){var d=document.getElementById("src");d.addEventListener("click",function(e){var r=d.getBoundingClientRect();'
         'if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()})})()</script>')
h = h.replace('</body>', extra+marque.TOGGLE_JS.replace('<script>','<script id="toggle">',1)+marque.SPLASH.replace('<script>','<script id="splash">',1)+'</body>', 1)

# 5. Le dessin laisse la place exacte de la barre du haut
H = "(document.querySelector('header').offsetHeight+14)"
h = re.sub(r'\{h:(?:\d+|\(document[^}]*?\+14\)),b:124,l:14\}:\{h:(?:\d+|\(document[^}]*?\+14\)),b:78,l:30\}',
           '{h:%s,b:124,l:14}:{h:%s,b:78,l:30}' % (H, H), h)
P.write_text(h, encoding='utf8')
