"""Bouton « Partager » : une image à télécharger ou à envoyer (paysage ou story, en couleur ou sombre), comme sur Europae Filius,
et les images d'aperçu des liens (apercu/*.png). Le même dessin sert aux deux : partage/partage.js, GÉNÉRÉ ici, chargé au premier clic.
Les textes sont dans le HTML de la fenêtre pour être traduits. Après un changement de dessin, de texte ou de chiffre :
générer, puis `node outils/apercus.cjs` (refait les images d'aperçu), puis générer encore (adresse des images à jour)."""
import hashlib, json, pathlib, re
import entrees
from entrees import tentacule, CREME, CLAIR, CORAIL, ENCRE, OCRE, TETE_G
D = pathlib.Path(__file__).resolve().parent; R = D.parent
BASE = 'https://etattentaculaire.lhumain.info/'
def fr(x, d=1): return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')

# ---------- Textes : grand titre, phrase, rubrique ----------
def _textes():
    t = (R/'taille/index.html').read_text(encoding='utf8'); i = t.index('const TREE = ') + 13
    arbre = json.loads(t[i:t.index('];\nconst SOURCES') + 1])
    n = lambda x: 1 + sum(n(c) for c in (x[2] if len(x) > 2 else []))
    co = json.loads((R/'data/cout.json').read_text(encoding='utf8'))
    jour = co['total_fonctions_meur']*1e6/co['population']/365
    return {'accueil': (f'{fr(co["part_pib"])}\u00a0%', f'du PIB dépensés par l’État, les collectivités et la Sécurité sociale en {co["annee"]}', 'Combien coûte l’État ?'),
            'taille': (f'{sum(n(b) for b in arbre[2])} cases', 'dans l’organigramme de l’État', 'Taille de l’État'),
            'medias': ('Médias d’État', 'Audiovisuel public français, médias supranationaux, médias subventionnés.', ''),
            'cout': (f'{fr(jour)} €', f'de dépenses publiques par habitant et par jour en {co["annee_fonctions"]}', 'Coût de l’État')}
TEXTES = _textes()
def cle(chemin):
    c = chemin.split('/')[0]; return c if c in TEXTES else 'accueil'

# ---------- Dessins ----------
def _pieuvre():
    g = tentacule([((830, 610), (742, 560), (690, 320), (602, 300))], 58, 10, CORAIL, '#f7b79c', 1, 26, debut=.1)
    d = tentacule([((990, 610), (1085, 600), (1080, 330), (1172, 272))], 58, 10, CORAIL, '#f7b79c', -1, 26, debut=.1)
    return g + d + f'<g transform="translate(910 402) scale(1.75)">{TETE_G}</g>'
def _svg(vb, corps): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, vb))}" width="{vb[2]*2}" height="{vb[3]*2}">{corps}</svg>'
def _dessins():
    corps = lambda k: re.sub(r'^<svg[^>]*>|</svg>$', '', entrees._IMG[k])
    nuit = corps('taille').replace(f'rx="8" fill="{ENCRE}"', f'rx="8" fill="{OCRE}"').replace(f'stroke="{CREME}" stroke-width="4"', f'stroke="{ENCRE}" stroke-width="4"')
    ondes = corps('medias').replace('class="onde"', 'opacity=".9"')
    V = {'accueil': (580, 150, 620, 470), 'taille': (0, 20, 300, 260), 'medias': (0, -20, 300, 290), 'cout': (20, -40, 960, 320)}
    A = {'accueil': _pieuvre(), 'taille': corps('taille'), 'taille-nuit': nuit, 'medias': ondes, 'cout': corps('cout')}
    d = {k: [V[k.split('-')[0]], _svg(V[k.split('-')[0]], c)] for k, c in A.items()}
    import marque
    d['icone'] = [(0, 0, 64, 64), marque.ICONE.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace('width="100%" height="100%"', 'width="256" height="256"')]
    return d

JS = r'''/* GÉNÉRÉ par outils/partage.py */
(function(){
var DESSINS=/*DESSINS*/,LOGO=/*LOGO*/,cache={};
/* place des dessins : x, y (coin du cadre) et échelle, en unités du format (paysage 1200 × 630, story 1080 × 1920) */
var PLACE={accueil:[[622,184,.93],[-10,790,1.77]],taille:[[660,112,1.6],[120,800,2.8]],medias:[[660,84,1.6],[150,822,2.6]],cout:[[640,44,1.62],[95,760,2.62]]};
function image(k){return cache[k]||(cache[k]=new Promise(function(ok){var i=new Image();i.onload=function(){ok(i)};i.onerror=function(){ok(null)};i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(DESSINS[k][1])}))}
function police(){return Promise.all(['700 80px "Source Serif 4"','400 40px "Source Serif 4"','500 30px Roboto'].map(function(f){return document.fonts.load(f,'État €').catch(function(){})}))}
/* cv : canvas ; o : {cle, sombre, titre, phrase, rubrique} */
window.etCarte=function(cv,W,H,o){
 var k=o.cle,nuit=k==='taille'&&o.sombre?'taille-nuit':k;
 return Promise.all([image(nuit),image('icone'),police()]).then(function(r){
  var c=cv.getContext('2d'),st=H>W,u=st?W/1080:W/1200,w=W/u,h=H/u,serif='"Source Serif 4",Georgia,serif';
  var fond=o.sombre?'#211a16':k==='taille'?'#d85a30':'#eeb04a',vague=o.sombre?'#eeb04a':'#2f2823',pied=o.sombre?'#2a2420':'#fff6ea';
  var clair=o.sombre||k==='taille',encre=clair?'#fff6ea':'#2a2420',gros=o.sombre?'#eeb04a':encre;
  cv.width=W;cv.height=H;c.setTransform(u,0,0,u,0,0);c.fillStyle=fond;c.fillRect(0,0,w,h);
  /* dessin, puis vague par-dessus */
  var p=PLACE[k][st?1:0],vb=DESSINS[nuit][0];if(r[0])c.drawImage(r[0],p[0],p[1],vb[2]*p[2],vb[3]*p[2]);
  var y=st?1530:540,l=st?135:120,a=st?17:15;c.fillStyle=vague;c.beginPath();c.moveTo(-l,h);c.lineTo(-l,y);
  for(var x=-l;x<w+l;x+=l){c.quadraticCurveTo(x+l/4,y-a*2,x+l/2,y);c.quadraticCurveTo(x+l*3/4,y+a*2,x+l,y)}
  c.lineTo(w+l,h);c.closePath();c.fill();
  /* textes */
  c.textAlign='left';c.textBaseline='alphabetic';
  var g=st?90:72,max=st?900:540,t=st?300:124;
  function lignes(s,m){var out=[],e='';s.split(' ').forEach(function(q){var n=e?e+' '+q:q;if(e&&c.measureText(n).width>m){out.push(e);e=q}else e=n});out.push(e);return out}
  function ecrit(s,y,f,col){c.font=f;c.fillStyle=col;c.fillText(s,g,y)}
  if(k!=='accueil'){
   var ic=st?84:52,yi=st?250:64;c.save();c.beginPath();if(c.roundRect)c.roundRect(g,yi,ic,ic,ic*.28);else c.rect(g,yi,ic,ic);c.clip();if(r[1])c.drawImage(r[1],g,yi,ic,ic);c.restore();
   c.font='700 '+(st?50:30)+'px '+serif;c.fillStyle=encre;c.fillText('État tentaculaire',g+ic+(st?22:14),yi+ic*.69);
   t=yi+ic+(st?92:62)}
  if(o.rubrique){ecrit(o.rubrique,t+(st?6:4),'700 '+(st?58:36)+'px '+serif,encre);t+=st?34:22}
  var z=k==='accueil'?(st?172:103):(st?200:130),L=k==='accueil'?o.titre.split(' '):[o.titre],plus=function(){return Math.max.apply(0,L.map(function(s){return c.measureText(s).width}))};
  do{c.font='700 '+z+'px '+serif}while(plus()>max&&--z>40);
  L.forEach(function(s){t+=z*.97;ecrit(s,t,'700 '+z+'px '+serif,gros)});
  var q=st?48:34;c.font='400 '+q+'px '+serif;lignes(o.phrase,st?860:480).forEach(function(s,i){ecrit(s,t+q*(i?1.32*i:0)+q*(st?1.8:1.8),'400 '+q+'px '+serif,encre)});
  /* pied : logo de L’humain et adresse du site */
  var ec=(st?250:172)/519,yl=st?1640:566;c.save();c.translate(g,yl);c.scale(ec,ec);c.translate(0,-13);c.fillStyle=pied;c.fill(new Path2D(LOGO),'evenodd');c.restore();
  c.textAlign='right';c.font='500 '+(st?34:24)+'px Roboto,Arial,sans-serif';c.fillStyle=pied;c.fillText('etattentaculaire.lhumain.info',w-g,yl+(st?38:25));
  return cv})};
var d=document.getElementById('partage');if(!d)return;
var $=function(s){return d.querySelector(s)},cv=$('canvas'),S={f:'paysage',s:false},tour=0,tx=[].map.call(d.querySelectorAll('.par-tx span'),function(x){return x.textContent});
function dessine(){d.querySelectorAll('[data-f],[data-s]').forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.f?b.dataset.f===S.f:(b.dataset.s==='1')===S.s))});
 cv.setAttribute('aria-label',tx.join('. '));var st=S.f==='story';
 return window.etCarte(cv,st?1080:1600,st?1920:840,{cle:d.dataset.c,sombre:S.s,titre:tx[0],phrase:tx[1],rubrique:tx[2]||''}).then(function(){d.classList.add('pret');prepare()})}
/* l'image est prête avant le clic : Safari refuse le partage si on la fabrique après */
var fichier=null;
function prepare(){var n=++tour;fichier=null;cv.toBlob(function(b){if(n===tour&&b)fichier=new File([b],'etat-tentaculaire-'+d.dataset.c+(S.f==='story'?'-story':'')+'.png',{type:'image/png'})},'image/png')}
d.addEventListener('click',function(e){var b=e.target.closest('[data-f],[data-s]');if(!b)return;if(b.dataset.f)S.f=b.dataset.f;else S.s=b.dataset.s==='1';dessine()});
var env=$('.par-e'),tel=$('.par-t'),cop=$('.par-c');
try{env.hidden=!(navigator.canShare&&navigator.canShare({files:[new File(['x'],'x.png',{type:'image/png'})]}))}catch(x){env.hidden=true}
tel.classList.toggle('plein',env.hidden);
env.onclick=function(){if(fichier)navigator.share({files:[fichier],title:'État tentaculaire'}).catch(function(){})};
tel.onclick=function(){if(!fichier)return;var u=URL.createObjectURL(fichier),a=document.createElement('a');a.href=u;a.download=fichier.name;d.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},8000)};
var fin;function copie(){cop.classList.add('ok');$('.par-st').textContent=cop.lastElementChild.textContent;clearTimeout(fin);fin=setTimeout(function(){cop.classList.remove('ok');$('.par-st').textContent=''},2200)}
cop.onclick=function(){var l=document.querySelector('link[rel=canonical]').href;
 function secours(){var t=document.createElement('textarea');t.value=l;t.style.cssText='position:fixed;opacity:0';d.appendChild(t);t.select();var ok=false;try{ok=document.execCommand('copy')}catch(x){}t.remove();cop.focus();if(ok)copie()}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(l).then(copie,secours);else secours()};
dessine();
})();
'''
def _js():
    logo = re.search(r' d="([^"]+)"', (D/'lhumain.svg').read_text(encoding='utf8'))[1]
    return JS.replace('/*DESSINS*/', json.dumps(_dessins(), ensure_ascii=False, separators=(',', ':'))).replace('/*LOGO*/', json.dumps(logo))
_v = None
def ecrire():
    """Écrit partage/partage.js ; renvoie son empreinte (adresse à jour après chaque changement)."""
    global _v
    if _v is None:
        s = _js(); (R/'partage').mkdir(exist_ok=True); (R/'partage/partage.js').write_text(s, encoding='utf8'); _v = hashlib.md5(s.encode()).hexdigest()[:8]
    return _v

# ---------- Bouton et fenêtre ----------
_tr = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICONE_P = _tr('<path d="M12 15V3.5M7.5 8 12 3.5 16.5 8"/><path d="M5 12v6.5A2.5 2.5 0 0 0 7.5 21h9a2.5 2.5 0 0 0 2.5-2.5V12"/>')
CROIX = _tr('<path d="M18 6 6 18M6 6l12 12"/>')
BOUTON = f'<button type="button" class="part-o" id="part-o" aria-label="Partager" title="Partager" aria-haspopup="dialog" aria-controls="partage">{ICONE_P}<span>Partager</span></button>'
def fenetre(chemin):
    k = cle(chemin); T = ''.join(f'<span>{t}</span>' for t in TEXTES[k] if t)
    return (f'<dialog class="part" id="partage" aria-labelledby="part-t" data-c="{k}" data-js="/partage/partage.js?v={ecrire()}"><div class="par-h"><h2 id="part-t">Partager</h2><button type="button" class="par-x" aria-label="Fermer">{CROIX}</button></div>'
            '<div class="par-r"><div class="seg" role="group" aria-label="Format de l’image"><button type="button" data-f="paysage" aria-pressed="true">Paysage</button><button type="button" data-f="story" aria-pressed="false">Story</button></div>'
            '<div class="seg" role="group" aria-label="Couleurs de l’image"><button type="button" data-s="0" aria-pressed="true">Couleur</button><button type="button" data-s="1" aria-pressed="false">Sombre</button></div></div>'
            f'<div class="par-v"><canvas role="img" width="1600" height="840"></canvas></div><div class="par-tx" hidden>{T}</div>'
            '<div class="par-b"><button type="button" class="par-e" hidden>Partager l’image</button><button type="button" class="par-t">Télécharger l’image</button>'
            '<button type="button" class="par-c"><span>Copier le lien</span><span>Lien copié</span></button></div><p class="par-st" role="status"></p></dialog>')

# le dessin (partage.js) n'est chargé qu'au premier clic
OUVRE = '''<script id="part-js">(function(){var d=document.getElementById('partage'),o=document.getElementById('part-o'),s;
o.onclick=function(){d.showModal();if(!s){s=document.createElement('script');s.src=d.dataset.js;s.onerror=function(){s.remove();s=0};document.body.append(s)}};
d.addEventListener('click',function(e){if(e.target===d||e.target.closest('.par-x'))d.close()});
addEventListener('keydown',function(e){if(d.open)e.stopPropagation()},true)})()</script>'''

CSS = '''.part-o{display:inline-flex;align-items:center;justify-content:center;gap:9px;height:42px;padding:0 17px;margin-left:auto;border-radius:999px;border:1px solid var(--ligne);background:var(--carte);color:var(--ink);font:600 15px/1 Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer;pointer-events:auto;flex-shrink:0;transition:border-color .2s,color .2s}
.ici+.part-o{margin-left:8px}.part-o+.menu-o{margin-left:0}.part-o svg{width:19px;height:19px;flex-shrink:0}.part-o path:first-child{transition:transform .35s cubic-bezier(.2,.8,.2,1)}
@media(hover:hover){.part-o:hover{border-color:var(--cor);color:var(--acc)}.part-o:hover path:first-child{transform:translateY(-2px)}}
.barre .part-o:focus-visible{outline:3px solid var(--cor);outline-offset:3px;border-radius:999px}
@media(max-width:760px){.ici+.part-o{margin-left:auto}}@media(max-width:600px){.part-o{width:40px;height:40px;padding:0}.part-o span{display:none}}
@media(max-width:374px){.barre .barre-l{padding-inline:10px;gap:6px}.barre .marque{gap:7px}.barre .marque-ico{width:34px;height:34px}.barre .marque-titre{font-size:16.5px}.barre :is(.marque-pub .sep,.soc-btn:nth-child(n+5)){display:none}.barre .part-o{width:38px}.barre .menu-o{min-width:68px;padding:0 10px}}
dialog.part{box-sizing:border-box;width:600px;max-width:calc(100vw - 24px);max-height:calc(100dvh - 24px);margin:auto;padding:18px 20px 20px;border:0;border-radius:22px;overflow:auto;overscroll-behavior:contain;background:var(--fond);color:var(--ink);font:16px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif}
dialog.part::backdrop{background:rgba(20,15,12,.66)}dialog.part[open]{animation:newsIn .4s cubic-bezier(.2,.8,.2,1)}.part *{box-sizing:border-box}
.par-h{display:flex;align-items:center;justify-content:space-between}.par-h h2{margin:0;padding:0;border:0;font:700 25px/1.1 "Source Serif 4",Georgia,serif;letter-spacing:-.01em;color:var(--ink)}
.par-x{width:42px;height:42px;margin-right:-6px;padding:0;border:0;border-radius:50%;display:grid;place-items:center;background:none;color:var(--ink);cursor:pointer}.par-x:hover{background:var(--soft)}.par-x svg{width:19px;height:19px}
.par-r{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}.par-r .seg>*{flex:1;padding:11px 6px}
.par-v{--h:294px;display:grid;place-items:center;height:var(--h)}.par-v canvas{display:block;max-width:100%;max-height:var(--h);border-radius:12px;opacity:0;transition:opacity .25s}.pret .par-v canvas{opacity:1}
.par-b{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.par-b button{flex:1 1 0;min-height:46px;padding:0 16px;border-radius:999px;border:1px solid var(--ligne);background:var(--carte);color:var(--ink);font:600 15px/1.15 Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer;transition:background .2s,border-color .2s}
.par-b button[hidden]{display:none}.par-b .par-e{flex-basis:100%}.par-b :is(.par-e,.plein){border-color:var(--ink);background:var(--ink);color:var(--fond)}
@media(hover:hover){.par-b button:hover{border-color:var(--cor)}.par-b :is(.par-e,.plein):hover{background:var(--acc);border-color:var(--acc)}}
.par-c{display:grid;place-items:center}.par-c span{grid-area:1/1}.par-c span:last-child,.par-c.ok span:first-child{visibility:hidden}.par-c.ok span:last-child{visibility:visible}
.par-st{position:absolute;width:1px;height:1px;margin:0;overflow:hidden;clip-path:inset(50%)}
.part button:focus-visible{outline:3px solid var(--cor);outline-offset:2px}
@media(max-width:600px){dialog.part{padding:14px 14px 16px;border-radius:20px}.par-v{--h:min(48dvh,380px)}.par-v:has(canvas[height="840"]){height:auto}.par-b button{padding:0 8px}}
@media(max-height:560px) and (min-width:561px){dialog.part{width:760px}.par-v{--h:max(120px,calc(100dvh - 262px))}}
@media(prefers-reduced-motion:reduce){dialog.part[open]{animation:none}.par-v canvas{transition:none}}
'''

# ---------- Aperçu du lien ----------
APERCU_ALT = {k: f'{T[2] + (" " if T[2].endswith("?") else " : ") if T[2] else ""}{T[0]}{" " if T[2] else ". "}{T[1]}' for k, T in TEXTES.items()}
def adresse(k, langue='fr'):
    f = R/f'apercu/{k}-{langue}.png'; v = hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else '0'
    return f'{BASE}apercu/{k}-{langue}.png?v={v}'
def meta(chemin):
    k = cle(chemin); u = adresse(k)
    return (f'<meta property="og:image" content="{u}"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="{APERCU_ALT[k]}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{u}">')
def anglais(h):
    return re.sub(re.escape(BASE) + r'apercu/(\w+)-fr\.png\?v=\w+', lambda m: adresse(m[1], 'en'), h)
