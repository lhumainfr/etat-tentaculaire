#!/usr/bin/env python3
"""Met en forme taille/index.html (l'organigramme, écrit à la main) comme les autres pages : même barre du haut
(marque, bouton Menu, vague), thèmes, écran d'intro (les sources sont listées dans le pied de page de Coût).
Idempotent. Lancé par generer.py."""
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marque
P = pathlib.Path(__file__).resolve().parent.parent/'taille/index.html'
h = P.read_text(encoding='utf8')

CSS_LOCAL = '''
/* Barre du haut : même principe que les autres pages (marque à gauche, menu à droite, vague dessous) */
html[data-theme] header{position:fixed;left:0;right:0;top:0;z-index:40;display:flex;flex-wrap:wrap;align-items:center;gap:14px;padding:12px 22px 0;background:var(--fond);border:0;pointer-events:none}
header .marque{pointer-events:auto}
header .vague{flex:0 0 100%;margin-top:2px;margin-bottom:-6px;pointer-events:none}
header a.marque-titre{display:block;line-height:1.05;color:var(--ink)}header .marque-pub a.lh{display:inline;line-height:normal;color:var(--ink)}
header .soc-btn{display:inline-flex;line-height:normal;color:var(--gris)}header .soc-btn svg{width:11px;height:11px}header .marque-ico svg{width:100%;height:100%}
header .marque-titre:hover{text-decoration:none}
html[data-theme] .n.p i,html[data-theme] #outils button:hover{background:var(--soft)}
html[data-theme] #fil,html[data-theme] #outils{background:var(--carte)}
html[data-theme] .n.o{color:var(--fond)}html[data-theme] .n.o span{color:var(--fond);opacity:.8}html[data-theme] .n.o i{background:var(--soft);color:var(--ink)}
html[data-theme] #fil button+button::before{color:var(--note)}
@media(max-width:1020px){header .marque-sub{display:none}}
@media(max-width:759px){html[data-theme] header{padding:10px 12px 0;gap:8px}}
'''
css = '<style id="marque-css">'+marque.VARS+marque.CSS+CSS_LOCAL+'</style>'
h = re.sub(r'<style id="marque-css">.*?</style>', '', h, flags=re.S)
h = re.sub(r'<link rel="alternate"[^>]*>', '', h)
h = h.replace('</head>', marque.hreflang('taille/')+css+'</head>', 1)

# 1. Barre du haut : marque + bouton Menu + vague
barre = marque.bloc('../')+marque.bouton_menu()+'<div class="vague" aria-hidden="true"></div>'
h = re.sub(r'<header>.*?</header>', lambda m: '<header>'+barre+'</header>', h, count=1, flags=re.S)

# 2. Sources : ni bouton ni fenêtre ici, la liste est dans le pied de page de Coût (const SOURCES reste la donnée d'origine)
h = re.sub(r'<dialog id="src">.*?</dialog>', '', h, flags=re.S)
h = re.sub(r"const dlg=\$\('#src'\);.*?\n", '', h)
h = re.sub(r"dlg\.querySelector\('ul'\).*?\n", '', h)
h = h.replace("e.key==='Escape'&&!dlg.open", "e.key==='Escape'")
# anciens boutons de thème de la barre d'outils
h = re.sub(r'<button type="button" class="theme-btn"[^>]*id="th".*?</button>', '', h, flags=re.S)

# 3. Thème, bascule, intro
h = re.sub(r'<script id="theme-head">.*?</script>', '', h, flags=re.S)
h = h.replace('<head>', '<head>'+marque.HEAD_JS.replace('<script>','<script id="theme-head">',1), 1)
h = h.replace('<html lang="fr">','<html lang="fr" data-theme="clair">',1)
for ident in ('toggle','splash','srcx'):
    h = re.sub(r'<script id="%s">.*?</script>' % ident, '', h, flags=re.S)
h = re.sub(r'<dialog class="(?:menu|news)".*?</dialog>', '', h, flags=re.S)
h = h.replace('</body>', marque.menu('../','taille','taille/')+marque.TOGGLE_JS.replace('<script>','<script id="toggle">',1)+marque.SPLASH.replace('<script>','<script id="splash">',1)+'</body>', 1)

# 4. Le dessin laisse la place exacte de la barre du haut
H = "(document.querySelector('header').offsetHeight+14)"
h = re.sub(r'\{h:(?:\d+|\(document[^}]*?\+14\)),b:124,l:14\}:\{h:(?:\d+|\(document[^}]*?\+14\)),b:78,l:30\}',
           '{h:%s,b:124,l:14}:{h:%s,b:78,l:30}' % (H, H), h)
P.write_text(h, encoding='utf8')
