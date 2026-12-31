#!/usr/bin/env python3
"""Injecte le bloc de marque dans taille/index.html (entre marqueurs, idempotent). Lancé par generer.py."""
import re, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marque
P = pathlib.Path(__file__).resolve().parent.parent/'taille/index.html'
h = P.read_text(encoding='utf8')
css = '<style id="marque-css">'+marque.VARS+marque.CSS+marque.TAILLE_THEME+'''header{align-items:center;padding:12px 22px 22px}header a.marque-titre{display:block;line-height:1.05;color:#222}header .marque-pub a.lh{display:inline;line-height:normal;color:#222}header .soc-btn{display:inline-flex;line-height:normal;color:#545454}header .soc-btn svg{width:11px;height:11px}header .marque-ico svg{width:100%;height:100%}.marque-titre{color:inherit}header .marque-titre:hover{text-decoration:none}@media(max-width:759px){header{padding:10px 12px 18px;gap:8px}#bd,#bs{position:fixed;right:12px;width:80px;height:30px;padding:0;margin:0;justify-content:center;font-size:13px;z-index:5;pointer-events:auto}#bd{top:8px}#bs{top:43px}}</style>'''
bloc = '<!--MARQUE-->'+marque.bloc('../')+'<!--/MARQUE-->'
# CSS
h = re.sub(r'<style id="marque-css">.*?</style>', '', h, flags=re.S)
h = h.replace('</head>', css+'</head>', 1)
# En-tête : remplace logo L’humain + h1 (première fois) ou le bloc déjà injecté
if '<!--MARQUE-->' in h:
    h = re.sub(r'<!--MARQUE-->.*?<!--/MARQUE-->', lambda m: bloc, h, flags=re.S)
else:
    h = re.sub(r'<header>.*?(<a id="bd")', lambda m: '<header>'+bloc+m.group(1), h, count=1, flags=re.S)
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
h = h.replace('{h:66,b:124,l:14}:{h:80,b:78,l:30}','{h:78,b:124,l:14}:{h:96,b:78,l:30}')
P.write_text(h, encoding='utf8')
