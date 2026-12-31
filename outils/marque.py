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
#et-intro .t-i{margin:0;font:700 40px/1.1 "Source Serif 4",Georgia,serif;color:#fbf7f0}
@keyframes etIn{to{opacity:1;transform:scale(1)}}
@keyframes etBalance{0%{transform:rotate(0)}30%{transform:rotate(-5deg)}60%{transform:rotate(4deg)}100%{transform:rotate(0)}}
'''

def bloc(prefixe, titre_lien=None):
    return f'''<div class="marque"><span class="marque-ico">{ICONE}</span><div class="marque-meta"><a class="marque-titre" href="{prefixe}">État tentaculaire</a><div class="marque-sub">Combien ça coûte ?</div><div class="marque-pub"><span>Proposé par</span><a class="lh" href="https://www.lhumain.info" target="_blank" rel="noopener noreferrer">L’humain</a><span class="sep" aria-hidden="true"></span>{SOCIALS}</div></div></div>'''

# Écran d'accueil animé : une fois par session, saute avec un clic, absent si mouvement réduit.
SPLASH = '''<script>(function(){try{if(sessionStorage.etSplash||matchMedia('(prefers-reduced-motion:reduce)').matches)return;sessionStorage.etSplash=1}catch(e){return}var d=document.createElement('div');d.id='et-intro';d.setAttribute('aria-hidden','true');d.innerHTML='<div class="carte-i"><div class="ico-i">'''+ICONE.replace("'","\\'")+'''</div><h1 class="t-i">État tentaculaire</h1></div>';document.body.appendChild(d);var f=function(){d.classList.add('fin');setTimeout(function(){d.remove()},700)};d.onclick=f;setTimeout(f,1800)})()</script>'''
