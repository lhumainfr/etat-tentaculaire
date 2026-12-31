#!/usr/bin/env python3
"""Injecte le bloc de marque dans taille/index.html (entre marqueurs, idempotent). Lancé par generer.py."""
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marque
P = pathlib.Path(__file__).resolve().parent.parent/'taille/index.html'
h = P.read_text(encoding='utf8')
css = '<style id="marque-css">'+marque.VARS+marque.CSS+marque.TAILLE_THEME+'''header{align-items:center;padding:12px 22px 22px}header a.marque-titre{display:block;line-height:1.05;color:#222}header .marque-pub a.lh{display:inline;line-height:normal;color:#222}header .soc-btn{display:inline-flex;line-height:normal;color:#545454}header .soc-btn svg{width:11px;height:11px}header .marque-ico svg{width:100%;height:100%}.marque-titre{color:inherit}header .marque-titre:hover{text-decoration:none}html[data-theme] dialog .dh{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:6px}html[data-theme] dialog .dh h2{margin:0}html[data-theme] dialog button.dx{width:36px;height:36px;padding:0;border-radius:11px;flex-shrink:0;display:grid;place-items:center;background:var(--soft);color:var(--ink);border:1px solid var(--ligne)}html[data-theme] dialog button.dx:hover{border-color:var(--cor)}html[data-theme] dialog ul{margin-bottom:0}#bs{background:transparent!important;height:36px;padding:0 14px;font-size:14px;color:var(--gris)}#bs:hover{color:var(--ink)}html[data-theme] header{position:fixed;z-index:40;background:color-mix(in srgb,var(--fond) 92%,transparent);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border-bottom:1px solid var(--ligne2);padding:10px 22px 10px}header{flex-wrap:nowrap}header .onglets{margin-left:auto}@media(max-width:1020px){header .marque-sub{display:none}header .onglets a,header .onglets .off{padding:9px 11px}}#bs{margin-left:10px;pointer-events:auto}@media(max-width:759px){html[data-theme] header{flex-wrap:wrap;padding:10px 12px 10px;gap:8px}header .onglets{order:3;margin-left:0}#bs{position:fixed;top:10px;right:12px;width:84px;height:36px;padding:0;margin:0;font-size:13px;z-index:5}}</style>'''
bloc = '<!--MARQUE-->'+marque.bloc('../')+marque.nav('../','taille')+'<!--/MARQUE-->'
# Nettoyage de l'ancien bouton Dépenses
h = re.sub(r'<a id="bd"[^>]*>.*?</a>', '', h, flags=re.S)
h = re.sub(r'#bd\{margin-left:auto[^\n]*\n#bd:hover[^\n]*\n#bs\{margin-left:8px\}\n@media\(max-width:759px\)\{#bd[^\n]*\n', '', h)
# Fenêtre Sources : croix de fermeture en haut à droite (plus de bouton en bas)
X = '<button type="button" class="dx" aria-label="Fermer"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg></button>'
if 'class="dh"' not in h:
    h = h.replace('<dialog id="src"><h2>Sources</h2>', '<dialog id="src"><div class="dh"><h2>Sources</h2>'+X+'</div>', 1)
h = h.replace('</ul><button>Fermer</button></dialog>', '</ul></dialog>', 1)
h = re.sub(r'<script id="srcx">.*?</script>', '', h, flags=re.S)
h = h.replace('</body>', '<script id="srcx">(function(){var d=document.getElementById("src");d.addEventListener("click",function(e){var r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()})})()</script></body>', 1)
# CSS
h = re.sub(r'<style id="marque-css">.*?</style>', '', h, flags=re.S)
h = h.replace('</head>', css+'</head>', 1)
# En-tête : remplace logo L’humain + h1 (première fois) ou le bloc déjà injecté
if '<!--MARQUE-->' in h:
    h = re.sub(r'<!--MARQUE-->.*?<!--/MARQUE-->', lambda m: bloc, h, flags=re.S)
else:
    h = re.sub(r'<header>.*?(<button id="bs")', lambda m: '<header>'+bloc+m.group(1), h, count=1, flags=re.S)
# Thème : script d'en-tête, bouton dans la barre d'outils, bascule
h = re.sub(r'<script id="theme-head">.*?</script>', '', h, flags=re.S)
h = h.replace('<head>', '<head>'+marque.HEAD_JS.replace('<script>','<script id="theme-head">',1), 1)
h = h.replace('<html lang="fr">','<html lang="fr" data-theme="clair">',1)
h = re.sub(r'<button type="button" class="theme-btn"[^>]*id="th".*?</button>', '', h, flags=re.S)
h = h.replace('<button id="zm"', marque.bouton_theme('id="th"')+'<button id="zm"', 1)
h = re.sub(r'<script id="toggle">.*?</script>', '', h, flags=re.S)
h = h.replace('</body>', marque.TOGGLE_JS.replace('<script>','<script id="toggle">',1)+'</body>', 1)
# Splash
h = re.sub(r'<script id="splash">.*?</script>', '', h, flags=re.S)
h = h.replace('</body>', marque.SPLASH.replace('<script>','<script id="splash">',1)+'</body>', 1)
# marge haute du dessin plus grande (en-tête plus haut)
H = "(document.querySelector('header').offsetHeight+14)"
h = re.sub(r'\{h:(?:\d+|\(document[^}]*?\+14\)),b:124,l:14\}:\{h:(?:\d+|\(document[^}]*?\+14\)),b:78,l:30\}','{h:%s,b:124,l:14}:{h:%s,b:78,l:30}' % (H, H),h)
P.write_text(h, encoding='utf8')
