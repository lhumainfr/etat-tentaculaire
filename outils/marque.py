"""Bloc de marque partagé (icône, titre, « Proposé par L’humain » + réseaux), modelé sur Europae Filius.
Utilisé par generer.py (accueil, médias, dépenses) et injecté dans taille/index.html entre marqueurs."""
import pathlib
D = pathlib.Path(__file__).resolve().parent
SOCIALS = (D/'socials.html').read_text(encoding='utf8')

ICONE = '''<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><defs><linearGradient id="etBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ee7a52"/><stop offset="1" stop-color="#b8431d"/></linearGradient></defs><rect width="64" height="64" fill="url(#etBg)"/><path d="M32 11c11 0 17 7.5 17 16 0 5-2 8-3.5 11 2.5 3 5.5 5 8 5.5-5 3-10 1-12.500-3-.8 3-2.200 5-4.200 6.500-.4-3 .4-5 1.200-6.500h-12c.8 1.500 1.600 3.500 1.200 6.500-2-1.500-3.400-3.500-4.200-6.500C21 42.500 16 44.500 11 41.500c2.500-.5 5.500-2.500 8-5.500C17.500 33 15 30 15 27c0-8.500 6-16 17-16z" fill="#fff" fill-opacity=".96"/><g fill="#2d2d2d"><circle cx="26" cy="27" r="3.200"/><circle cx="38" cy="27" r="3.200"/></g></svg>'''

CSS = '''
.marque{display:flex;align-items:center;gap:13px;min-width:0;pointer-events:auto}
.marque-ico{width:50px;height:50px;border-radius:14px;flex-shrink:0;overflow:hidden;box-shadow:0 6px 18px rgba(0,0,0,.25),inset 0 1px 0 rgba(255,255,255,.3);display:block}
.marque-meta{display:flex;flex-direction:column;gap:2px;min-width:0}
.marque-titre{font:700 25px/1.05 "Source Serif 4",Georgia,serif;color:#222;text-decoration:none;white-space:nowrap}
.marque-sub{font:500 12px/1.25 Roboto,"Helvetica Neue",Arial,sans-serif;color:#545454}
.marque-pub{display:flex;align-items:center;gap:6px;margin-top:3px;white-space:nowrap;font:11.2px Roboto,"Helvetica Neue",Arial,sans-serif;color:#6a6a6a}
.marque-pub a.lh{color:#222;font-weight:700;text-decoration:none;border-bottom:1px solid #d85a30}
.marque-pub a.lh:hover{color:#a8431f}
.marque-pub .sep{width:1px;height:12px;background:#c9c9c9;flex-shrink:0}
.journal-socials{display:inline-flex;align-items:center;gap:4px;flex-shrink:0}
.soc-btn{width:21px;height:21px;border-radius:6px;display:inline-flex;align-items:center;justify-content:center;background:#fff;border:.5px solid #c9c9c9;color:#545454;text-decoration:none;transition:all .25s}
.soc-btn:hover{border-color:#d85a30;color:#a8431f;transform:translateY(-1px)}
@media(max-width:600px){.marque{gap:9px}.marque-ico{width:40px;height:40px;border-radius:11px}.marque-titre{font-size:19px}.marque-sub{display:none}.marque-pub{font-size:10.5px;gap:4px}.soc-btn{width:19px;height:19px}}
#et-intro{position:fixed;inset:0;z-index:9999;display:flex;align-items:center;justify-content:center;background:radial-gradient(ellipse at 50% 28%,#2d2b27 0%,#141311 52%,#080807 100%);transition:opacity .6s ease,visibility .6s ease;cursor:pointer}
#et-intro.fin{opacity:0;visibility:hidden;pointer-events:none}
#et-intro .carte-i{display:flex;flex-direction:column;align-items:center;opacity:0;transform:scale(.9);animation:etIn .9s ease forwards .1s}
#et-intro .ico-i{width:110px;height:110px;border-radius:28px;overflow:hidden;margin-bottom:20px;box-shadow:0 16px 40px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.25);animation:etBalance 1.2s ease .5s both}
#et-intro .t-i{margin:0;padding:0;border:0;font:700 40px/1.1 "Source Serif 4",Georgia,serif;color:#fbf7f0}
@keyframes etIn{to{opacity:1;transform:scale(1)}}
@keyframes etBalance{0%{transform:rotate(0)}30%{transform:rotate(-5deg)}60%{transform:rotate(4deg)}100%{transform:rotate(0)}}
'''

def bloc(prefixe, titre_lien=None):
    return f'''<div class="marque"><span class="marque-ico">{ICONE}</span><div class="marque-meta"><a class="marque-titre" href="{prefixe}">État tentaculaire</a><div class="marque-sub">Combien ça coûte ?</div><div class="marque-pub"><span>Proposé par</span><a class="lh" href="https://www.lhumain.info" target="_blank" rel="noopener noreferrer">L’humain</a><span class="sep" aria-hidden="true"></span>{SOCIALS}</div></div></div>'''

# Écran d'accueil animé : une fois par session, saute avec un clic, absent si mouvement réduit.
SPLASH = '''<script>(function(){try{if(sessionStorage.etSplash||matchMedia('(prefers-reduced-motion:reduce)').matches)return;sessionStorage.etSplash=1}catch(e){return}var d=document.createElement('div');d.id='et-intro';d.setAttribute('aria-hidden','true');d.innerHTML='<div class="carte-i"><div class="ico-i">'''+ICONE.replace("'","\\'")+'''</div><h1 class="t-i">État tentaculaire</h1></div>';document.body.appendChild(d);var f=function(){d.classList.add('fin');setTimeout(function(){d.remove()},700)};d.onclick=f;setTimeout(f,1800)})()</script>'''

# ---------- Thèmes : « Papier » (clair, papier chaud) et « Encre » (sombre) ----------
MAP = [('background:#fff','background:var(--carte)'),('#f4f4f4','var(--fond)'),('#222','var(--ink)'),('#545454','var(--gris)'),
       ('#6a6a6a','var(--note)'),('#c9c9c9','var(--ligne)'),('#ebebeb','var(--soft)'),('#a8431f','var(--acc)'),('#d85a30','var(--cor)'),
       ('#e3e3e3','var(--ligne2)'),('#444','var(--tx)'),('#f7f1ee','var(--env)')]
def themed(css):
    for a, b in MAP: css = css.replace(a, b)
    return css

_i = CSS.index('#et-intro{')
CSS = themed(CSS[:_i]) + CSS[_i:]

VARS = '''html[data-theme=clair],:root{color-scheme:light;--fond:#f6f1ea;--carte:#fffdf9;--ink:#2a2420;--gris:#5c524a;--note:#7a6f66;--ligne:#d6cbbf;--ligne2:#e8dfd4;--soft:#ebe3d8;--acc:#a8431f;--cor:#d85a30;--env:#f6ece4;--tx:#4a413a;--corail:#d85a30;--corail-f:#99431d}
html[data-theme=sombre]{color-scheme:dark;--fond:#15110e;--carte:#211a16;--ink:#f3ece4;--gris:#b5a89c;--note:#968a7f;--ligne:#3b312a;--ligne2:#2e2621;--soft:#2c2420;--acc:#f08a63;--cor:#ee7a52;--env:#2a201b;--tx:#d9cfc5;--corail:#ee7a52;--corail-f:#c9552b}
.theme-btn{width:34px;height:34px;border-radius:50%;border:1px solid var(--ligne);background:var(--carte);color:var(--gris);display:inline-grid;place-items:center;cursor:pointer;padding:0;pointer-events:auto}
.theme-btn:hover{border-color:var(--cor);color:var(--acc)}.src-btn+.theme-btn{margin-left:0}.theme-btn svg{width:17px;height:17px}
.marque-ico:hover{animation:etBalance 1s ease}
.vague{height:12px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='12' viewBox='0 0 48 12'%3E%3Cpath d='M0 6q6-7 12 0t12 0 12 0 12 0' fill='none' stroke='%23d85a30' stroke-width='1.6' stroke-opacity='.75' stroke-linecap='round'/%3E%3Ccircle cx='6' cy='9.2' r='1' fill='%23d85a30' fill-opacity='.5'/%3E%3Ccircle cx='30' cy='9.2' r='1' fill='%23d85a30' fill-opacity='.5'/%3E%3C/svg%3E") repeat-x left center}
'''
TAILLE_THEME = '''html[data-theme] .n.p i,html[data-theme] #outils button:hover{background:var(--soft)}
html[data-theme] header{background:linear-gradient(var(--fond) 62%,transparent)}
html[data-theme] #fil,html[data-theme] #outils,html[data-theme] #bs,html[data-theme] #bd,html[data-theme] dialog{background:var(--carte)}
html[data-theme] dialog li{border-top-color:var(--ligne2)}
html[data-theme] .n.o,html[data-theme] dialog button{color:var(--fond)}html[data-theme] .n.o span{color:var(--fond);opacity:.8}html[data-theme] .n.o i{background:var(--soft);color:var(--ink)}
html[data-theme] header a{color:var(--gris)}html[data-theme] #fil button+button::before{color:var(--note)}
html[data-theme] header a.marque-titre,html[data-theme] header .marque-pub a.lh{color:var(--ink)}html[data-theme] header .soc-btn{color:var(--gris)}
'''
HEAD_JS = '''<script>(function(){try{var q=new URLSearchParams(location.search).get('theme');if(q==='clair'||q==='sombre')localStorage.etTheme=q;document.documentElement.dataset.theme=localStorage.etTheme||'clair'}catch(e){document.documentElement.dataset.theme='clair'}})()</script>'''
ICONE_THEME = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 3.5v17" /><path d="M12 3.5a8.5 8.5 0 0 1 0 17z" fill="currentColor"/></svg>'
def bouton_theme(extra=''):
    return f'<button type="button" class="theme-btn" data-theme-toggle {extra} aria-label="Changer de thème, clair ou sombre" title="Clair / sombre">{ICONE_THEME}</button>'
ICONE_SRC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M4 5.5v16M9 8h7"/></svg>'
def bouton_sources():
    return f'<button type="button" class="theme-btn src-btn" id="bs" aria-label="Sources de cette page" title="Sources">{ICONE_SRC}</button>'
TOGGLE_JS = '''<script>document.addEventListener('click',function(e){var b=e.target.closest('[data-theme-toggle]');if(!b)return;var n=document.documentElement.dataset.theme==='sombre'?'clair':'sombre';document.documentElement.dataset.theme=n;try{localStorage.etTheme=n}catch(x){}})</script>'''

# ---------- Menu : onglets identiques sur toutes les pages ----------
ONGLETS = [('taille','Taille','taille/'),('cout','Coût','cout/'),('medias','Médias','medias/')]
NAV_CSS = '''.onglets{display:flex;align-items:center;gap:2px;background:var(--soft);border:1px solid var(--ligne2);padding:3px;border-radius:999px;pointer-events:auto;font:600 14px/1 Roboto,"Helvetica Neue",Arial,sans-serif}
.onglets a,.onglets .off{padding:9px 15px;border-radius:999px;color:var(--gris);text-decoration:none;white-space:nowrap;display:block;line-height:1}
.onglets a:hover{color:var(--ink)}
.onglets a[aria-current=page]{background:var(--carte);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.18)}
.onglets .off{opacity:.55;cursor:default}.onglets .off small{font-weight:500;font-size:10px;margin-left:5px;color:var(--note)}
.onglets .sep{width:1px;height:18px;background:var(--ligne);margin:0 4px}
@media(max-width:600px){.onglets{width:100%;font-size:13px}.onglets a,.onglets .off{flex:1;text-align:center;padding:9px 4px}.onglets .off small{display:none}.onglets .sep{display:none}}
'''
def nav(prefixe, actif=''):
    out = ['<nav class="onglets" aria-label="Sections du site">']
    for k, nom, chemin in ONGLETS:
        if k == 'medias': out.append('<span class="sep" aria-hidden="true"></span>')
        if chemin is None:
            out.append(f'<span class="off" aria-disabled="true" title="En préparation">{nom}<small>bientôt</small></span>')
        else:
            cur = ' aria-current="page"' if k == actif else ''
            out.append(f'<a href="{prefixe}{chemin}"{cur}>{nom}</a>')
    out.append('</nav>')
    return ''.join(out)
CSS = CSS + themed(NAV_CSS)
