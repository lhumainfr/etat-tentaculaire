"""La pieuvre du pied de page. Les vagues avancent, et de temps en temps, quand le pied de page est à l'écran :
un tentacule sort et salue, un autre emporte une pièce, elle regarde autour d'elle, ou elle plonge et ressort ailleurs.
On la touche : elle plonge. Immobile si le mouvement réduit est demandé. Aucun texte."""
import entrees
HTML = (f'<div class="pied-o" aria-hidden="true"><svg class="po-s"></svg><div class="po-t">{entrees.TETE}</div></div>'
        '<div class="pied-w" aria-hidden="true"><i></i></div>')
CSS = """
footer.pied{isolation:isolate;background:none}footer.pied::after{content:"";position:absolute;inset:0;z-index:0;background:var(--pf)}
.pied-i{z-index:1}
.pied-w{position:absolute;left:0;right:0;bottom:calc(100% - 1px);height:22px;overflow:hidden;z-index:0}
.pied-w i{position:absolute;left:-88px;right:0;top:0;bottom:0;background:var(--pf);-webkit-mask:var(--vg) repeat-x left bottom/88px 22px;mask:var(--vg) repeat-x left bottom/88px 22px;--vg:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 88 22' preserveAspectRatio='none'%3E%3Cpath d='M0 22V11Q22-7 44 11T88 11V22Z'/%3E%3C/svg%3E");animation:poVague 9s linear infinite}
@keyframes poVague{to{transform:translateX(88px)}}
.pied-o{position:absolute;left:50%;bottom:100%;width:min(1004px,calc(100% - 36px));height:130px;transform:translateX(-50%);z-index:-1;pointer-events:none}
.po-s{position:absolute;inset:0;width:100%;height:100%;overflow:visible;will-change:transform}
.po-t{position:absolute;left:calc(100% - 114px);bottom:-11px;width:104px;pointer-events:auto;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .8s cubic-bezier(.3,.9,.3,1.12)}
.po-t svg{display:block;width:100%;height:auto;animation:poFlotte 4.5s ease-in-out infinite}@keyframes poFlotte{50%{transform:translateY(5px) rotate(-1.5deg)}}
.po-t.mi{transform:translateY(32px)}.po-t.bas{transform:translateY(135px);transition:transform .5s cubic-bezier(.5,0,.8,.4)}
.po-t .regard{translate:var(--rx,0) var(--ry,0);transition:translate .35s cubic-bezier(.2,.8,.2,1)}
.po-t svg>g{transform-box:fill-box;transform-origin:50% 50%}.po-t.cl svg>g{animation:poCil .26s ease-in-out}@keyframes poCil{50%{scale:1 .06}}
@media(prefers-reduced-motion:reduce){.pied-w i,.po-t svg{animation:none}.po-t{transition:none;cursor:auto}}
"""
JS = """<script>(function(){var O=document.querySelector('.pied-o');if(!O||matchMedia('(prefers-reduced-motion:reduce)').matches||!window.IntersectionObserver)return;
var S=O.querySelector('.po-s'),T=O.querySelector('.po-t'),NS='http://www.w3.org/2000/svg',H=130,vu=false,pris=false,minu,dern='',L=[],G=[],raf=0,avant=0;
function el(n,a,p){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e}
function att(ms){return new Promise(function(r){setTimeout(r,ms)})}
function hasard(a,b){return a+Math.random()*(b-a)}
function doux(x){return x<0?0:x>1?1:1-Math.pow(1-x,3)}
function centre(){return T.offsetLeft+52}
/* tentacule : une ligne qui ondule, épaissie, avec ses ventouses */
function sort(o){return new Promise(function(fin){o.g=el('g',{},S);if(o.piece){o.c=el('g',{},o.g);el('circle',{r:19,fill:'#eeb04a'},o.c);el('circle',{r:15,fill:'none',stroke:'#fff6ea','stroke-opacity':.75,'stroke-width':2},o.c);
el('path',{d:'M8-7a9 9 0 1 0 0 14M-10-2.500H4M-10 2.500H3',fill:'none',stroke:'#2a2420','stroke-width':3.200,'stroke-linecap':'round'},o.c)}
o.p=el('path',{fill:'#d85a30'},o.g);o.v=[];for(var i=0;i<11;i++)o.v.push(el('circle',{fill:'#f7b79c'},o.g));o.t0=performance.now();o.fin=fin;L.push(o);tourne()})}
function trace(o,t){var e=(t-o.t0)/1000,k=e<o.d-.7?doux(e/1):1-Math.pow(Math.max(0,(e-o.d+.7)/.7),2);if(e>=o.d){o.g.remove();o.fin();return false}
var N=24,x=o.x,y=H+34+(1-k)*(o.l+40),q=o.l/N,g=[],d=[],P=[];
for(var i=0;i<=N;i++){var s=i/N,a=-Math.PI/2+o.s*(o.c0+o.cb*s*s)+Math.sin(e*o.w-s*3.4)*.62*s,w=(30-23*s)/2,nx=-Math.sin(a),ny=Math.cos(a);
g.push((x+nx*w).toFixed(1)+' '+(y+ny*w).toFixed(1));d.unshift((x-nx*w).toFixed(1)+' '+(y-ny*w).toFixed(1));P.push([x+nx*w*.42*o.s,y+ny*w*.42*o.s,w*.3]);if(i<N){x+=Math.cos(a)*q;y+=Math.sin(a)*q}}
o.p.setAttribute('d','M'+g.join('L')+'A3.500 3.500 0 0 0 '+d.join('L')+'Z');
o.v.forEach(function(c,j){var p=P[3+j*2]||P[N];c.setAttribute('cx',p[0].toFixed(1));c.setAttribute('cy',p[1].toFixed(1));c.setAttribute('r',p[2].toFixed(1))});
if(o.c)o.c.setAttribute('transform','translate('+x.toFixed(1)+' '+(y-15).toFixed(1)+') rotate('+(Math.sin(e*o.w)*14).toFixed(1)+')');return true}
function gicle(x){for(var i=0;i<9;i++){var c=el('circle',{r:hasard(3,7).toFixed(1),fill:getComputedStyle(O.parentNode).getPropertyValue('--pf').trim()},S);G.push({c:c,x:x+hasard(-38,38),y:H-8,vx:hasard(-75,75),vy:hasard(-270,-150)})}tourne()}
function pas(t){raf=0;var dt=Math.min(.04,(t-avant)/1000||.016);avant=t;L=L.filter(function(o){return trace(o,t)});
G=G.filter(function(b){b.vy+=620*dt;b.x+=b.vx*dt;b.y+=b.vy*dt;if(b.y>H+20){b.c.remove();return false}b.c.setAttribute('cx',b.x.toFixed(1));b.c.setAttribute('cy',b.y.toFixed(1));return true});if(L.length||G.length)tourne()}
function tourne(){if(!raf)raf=requestAnimationFrame(pas)}
function regarde(x,y){T.style.setProperty('--rx',x+'px');T.style.setProperty('--ry',(y||0)+'px')}
function cligne(){T.classList.remove('cl');void T.offsetWidth;T.classList.add('cl')}
/* une place libre, assez loin de la tête */
function place(m){var W=O.offsetWidth,c=centre();for(var i=0;i<20;i++){var x=hasard(40,W-40);if(Math.abs(x-c)>m)return x}return c>W/2?46:W-46}
function vers(x){regarde(x<centre()?-10:10,-3)}
var A={
 salue:function(){var W=O.offsetWidth,s=centre()>W/2?-1:1;vers(centre()+s*80);return sort({x:centre()+s*74,l:138,s:s,c0:.12,cb:.7,w:5.2,d:3.6})},
 deux:function(){var c=centre(),W=O.offsetWidth,r=[];regarde(0,-6);[-1,1].forEach(function(s){var x=c+s*70;if(x>16&&O.getBoundingClientRect().left+x<document.documentElement.clientWidth-24)r.push(sort({x:x,l:s<0?132:118,s:s,c0:.05,cb:s<0?1.1:.5,w:4,d:3.4}))});return Promise.all(r)},
 loin:function(){var x=place(130);vers(x);return sort({x:x,l:146,s:x<centre()?1:-1,c0:.1,cb:1.5,w:2.8,d:4.2})},
 piece:function(){var x=place(120);vers(x);return sort({x:x,l:128,s:x<centre()?1:-1,c0:.08,cb:.5,w:3,d:4,piece:1})},
 regarde:function(){regarde(-11);return att(900).then(function(){regarde(11);return att(900)}).then(cligne).then(function(){return att(400)})},
 plonge:function(){gicle(centre());T.classList.add('bas');return att(1100).then(function(){var W=O.offsetWidth,x=place(Math.min(170,W*.35));T.style.transition='none';T.style.left=Math.max(0,Math.min(W-104,x-52))+'px';void T.offsetWidth;T.style.transition='';regarde(-10);T.classList.add('mi');T.classList.remove('bas');return att(1000)})
 .then(function(){regarde(10);return att(800)}).then(function(){gicle(centre());regarde(0);T.classList.remove('mi');return att(900)})}};
var N=Object.keys(A);
function joue(n){if(pris)return;pris=true;clearTimeout(minu);dern=n;A[n]().then(function(){regarde(0);cligne();pris=false;prevoit(hasard(2500,5500))})}
function prevoit(ms){clearTimeout(minu);if(vu&&!pris)minu=setTimeout(function(){if(!vu)return;if(document.hidden)return prevoit(3000);var c=N.filter(function(n){return n!==dern});joue(c[Math.floor(Math.random()*c.length)])},ms)}
var premier=true;new IntersectionObserver(function(l){vu=l[0].isIntersecting;if(!vu)return clearTimeout(minu);if(premier){premier=false;setTimeout(function(){if(vu)joue('salue');else premier=true},700)}else prevoit(1500)},{threshold:.6}).observe(O);
T.addEventListener('click',function(){joue('plonge')});
addEventListener('resize',function(){if(T.style.left&&T.offsetLeft>O.offsetWidth-104)T.style.left=''});
window.pieuvrePied=joue})()</script>"""
