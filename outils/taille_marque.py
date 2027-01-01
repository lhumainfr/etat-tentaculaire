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
html[data-theme] .n.p i,html[data-theme] #outils button:hover{background:var(--soft)}
html[data-theme] #fil,html[data-theme] #outils{background:var(--carte)}
html[data-theme] .n.o{color:var(--fond)}html[data-theme] .n.o span{color:var(--fond);opacity:.8}html[data-theme] .n.o i{background:var(--soft);color:var(--ink)}
@media(min-width:760px){#fil,#outils{bottom:calc(14px + var(--mini))}}@media(max-width:759px){#fil{bottom:calc(62px + var(--mini))}#outils{bottom:calc(10px + var(--mini))}}
html[data-theme] #fil button+button::before{color:var(--note)}
'''
h = re.sub(r'<meta (?:property="og:image|name="twitter:)[^>]*>', '', h)
css = '<style id="marque-css">'+marque.VARS+marque.CSS+CSS_LOCAL+'</style>'
h = re.sub(r'<style id="marque-css">.*?</style>', '', h, flags=re.S)
h = re.sub(r'<link rel="alternate"[^>]*>', '', h)
# description, type et langue pour les moteurs de recherche et les partages : même texte que og:description
h = re.sub(r'<meta (?:name="(?:description|claude:search)"|property="og:(?:type|locale)")[^>]*>\n?|<link rel="canonical"[^>]*>', '', h)
h = h.replace('</head>', marque.tete(re.search(r'og:description" content="([^"]*)"', h)[1], 'taille/')+marque.partage.meta('taille/')+marque.hreflang('taille/')+css+'</head>', 1)

# 1. Barre du haut : marque + bouton Menu + vague ; en bas, une ligne avec apparence et langue
h = re.sub(r'<footer class="mini">.*?</footer>', '', h, flags=re.S)
h = re.sub(r'<header[^>]*>.*?</header>', lambda m: marque.barre('../', 'taille/') + marque.mini('../', 'taille/'), h, count=1, flags=re.S)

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
h = re.sub(r'<script>\(function\(\)\{var H=\{380:36.*?</script>', '', h, flags=re.S)
for ident in ('toggle','splash','srcx','part-js','insc'):
    h = re.sub(r'<script id="%s">.*?</script>' % ident, '', h, flags=re.S)
h = re.sub(r'<dialog class="(?:menu|news|part)".*?</dialog>', '', h, flags=re.S)
h = h.replace('</body>', marque.menu('../','taille/')+marque.TOGGLE_JS.replace('<script>','<script id="toggle">',1)+marque.SPLASH.replace('<script>','<script id="splash">',1)+'</body>', 1)

# Sans JavaScript (ou pour un moteur de recherche) : lien vers la version en liste
h = re.sub(r'<noscript>.*?</noscript>', '', h, flags=re.S)
h = h.replace('<main id="scene">', '<noscript><p style="position:fixed;left:0;right:0;top:40%;text-align:center;z-index:25">L’organigramme dessiné a besoin de JavaScript. <a href="../taille/liste/">Le lire en liste</a></p></noscript><main id="scene">', 1)

# Titre de la page pour les lecteurs d'écran (le dessin n'en affiche pas)
h = re.sub(r'<h1 id="titre".*?</h1>', '', h)
h = h.replace('<main id="scene">', marque.titre('La taille de l’État') + '<main id="scene">', 1)

# 4. Le dessin laisse la place exacte de la barre du haut
H = "(document.querySelector('header').offsetHeight+14)"
B = "document.querySelector('.mini').offsetHeight"
h, n = re.subn(r'const marge=\(\)=>.*', lambda m: 'const marge=()=>etroit?{h:%s,b:120+%s,l:14}:{h:%s,b:74+%s,l:30};' % (H, B, H, B), h); assert n == 1
P.write_text(h, encoding='utf8')
