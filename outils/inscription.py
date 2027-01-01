"""Inscription gratuite à la newsletter. Pied de page et menu : un bouton qui ouvre la petite fenêtre (marque.NEWS). Dedans, le formulaire
officiel de Substack (lhumain.info/embed), chargé seulement à l'ouverture. On n'en montre que le champ (et le message d'erreur dessous) :
la description parle de l'offre payante, et les conditions sont reprises dans un déroulé discret. Le contenu de Substack est centré en
hauteur : la place du champ dépend du nombre de lignes de la présentation (au-dessus) et des conditions (au-dessous), donc de la police de
l'appareil (une ligne de plus sur iPhone). Le script compose ces deux textes, invisibles, avec la même police et la même largeur, et en
déduit la place du champ : 352 + (présentation - conditions) / 2 dans une iframe de 600 px. PRESENTATION et CONDITIONS = textes de Substack ;
`verifier()` (appelé par generer.py) prévient s'ils ont changé en ligne. Si Substack change sa mise en page, refaire la mesure ; le lien de
secours est dans le déroulé."""
import html, json, re, urllib.request
import entrees
PRESENTATION = '🗞️ Journal libéral indépendant. Info factuelle & opinion réaliste 👇💌 Recevez la lettre gratuitement ou souscrivez à l’abonnement à L’humain Plus'
CONDITIONS = 'En vous abonnant, vous acceptez les Conditions d’utilisation de Substack, notre Politique de confidentialité et notre avis de collecte d’informations'


def verifier():
    """Prévient si les textes de Substack qui servent à placer le champ ont changé en ligne (sans bloquer hors connexion)."""
    try:
        h = urllib.request.urlopen(urllib.request.Request(EMBED, headers={'User-Agent': 'Mozilla/5.0'}), timeout=8).read().decode()
    except Exception:
        return print('inscription : formulaire Substack non vérifié (hors connexion)')
    for nom, classe, fin, attendu in (('PRESENTATION', 'publication-tagline', '</p>', PRESENTATION), ('CONDITIONS', 'embed-tos', '</div>', CONDITIONS)):
        m = re.search(r'class="' + classe + r'"[^>]*>(.*?)' + fin, h, re.S)
        t = ' '.join(html.unescape(re.sub('<[^>]+>', '', m[1])).split()) if m else None
        if t != attendu:
            print(f'ATTENTION inscription.{nom} : Substack affiche maintenant {t!r}, à recopier dans outils/inscription.py')


EMBED = 'https://www.lhumain.info/embed'
_x = 'target="_blank" rel="noopener"'
FORM = (f'<div class="ns"><div class="ns-f" role="group" aria-label="Formulaire d’inscription à la newsletter, fourni par Substack"></div>'
        f'<details class="ns-c"><summary>En vous abonnant, vous acceptez les conditions</summary><p><a href="https://www.lhumain.info/tos" {_x}>Conditions d’utilisation de Substack</a>, <a href="https://www.lhumain.info/privacy" {_x}>politique de confidentialité</a> et <a href="https://substack.com/ccpa#personal-data-collected" {_x}>avis de collecte d’informations</a>.</p>'
        f'<p>Le formulaire ne s’affiche pas ? <a href="{EMBED}" {_x}>L’ouvrir sur Substack</a></p></details></div>')
ENCART = ('<section class="pied-ns" aria-labelledby="ns-t"><div class="pied-ns-v">' + entrees.LETTRE + '</div><div class="pied-ns-t"><h2 id="ns-t">Inscrivez-vous à la newsletter</h2>'
          '<p>Les prochains articles de L’humain par e-mail, gratuitement.</p></div><button type="button" data-news aria-haspopup="dialog">S’inscrire</button></section>')
CSS = """
.ns{width:380px;max-width:100%;margin:0 auto}.ns-f{position:relative;height:76px;overflow:hidden;overflow:clip;background:#f4f4f4}
.ns-f iframe{position:absolute;left:50%;border:0;height:600px;transform-origin:0 0;color-scheme:light}
.ns-c{font:12px/1.5 Roboto,"Helvetica Neue",Arial,sans-serif;color:#6f655d;text-align:center}.ns-c summary{display:block;width:max-content;max-width:100%;margin:0 auto;padding:6px 8px;cursor:pointer;list-style:none;border-radius:8px}.ns-c summary::-webkit-details-marker{display:none}
.ns-c summary::after{content:"";display:inline-block;width:5px;height:5px;margin:0 2px 2px 8px;border:solid currentColor;border-width:0 1.3px 1.3px 0;transform:rotate(45deg);transition:transform .2s}.ns-c[open] summary::after{transform:translateY(3px) rotate(225deg)}.ns-c summary:hover{color:#2a2420}
.ns-c summary:focus-visible{outline:2px solid #a8431f}
"""
PIED_CSS = """
.pied-ns{display:flex;align-items:center;gap:26px;margin:0 0 42px;padding:0 30px 0 0;min-height:124px;border-radius:20px;background:#d85a30;color:#fff;overflow:hidden}
.pied-ns-v{align-self:stretch;position:relative;width:240px;flex-shrink:0}.pied-ns-v svg{position:absolute;inset:0;width:100%;height:100%}.pied-ns-v .env{transition:transform .5s cubic-bezier(.2,.9,.25,1.15)}
.pied-ns-t{flex:1;padding:18px 0}.pied-ns h2{margin:0;padding:0;border:0;font:700 25px/1.15 "Source Serif 4",Georgia,serif;letter-spacing:-.01em;color:inherit;text-wrap:balance}.pied .pied-ns p{margin:5px 0 0;font-size:15px;line-height:1.4;color:#fff;max-width:none}
.pied-ns button{flex-shrink:0;height:46px;padding:0 24px;border:0;border-radius:999px;background:#fff6ea;color:#2a2420;font:600 15px/1 Roboto,"Helvetica Neue",Arial,sans-serif;cursor:pointer;transition:background .2s,color .2s}
@media(hover:hover){.pied-ns button:hover{background:#2a2420;color:#fff6ea}.pied-ns:hover .env{transform:translate(4px,4px) rotate(-3deg)}}
footer.pied .pied-ns :focus-visible{outline:3px solid #2a2420;outline-offset:3px}
@media(max-width:820px){.pied-ns{gap:18px;padding-right:22px;margin-bottom:34px}.pied-ns h2{font-size:22px}}
@media(max-width:600px){.pied-ns{display:grid;grid-template-columns:104px 1fr;gap:0 14px;padding:0 16px 16px 0}.pied-ns-v{width:auto;height:100%;min-height:96px;overflow:hidden}.pied-ns-v svg{width:230px;left:-12px;right:auto}.pied-ns-t{padding:16px 0 12px}.pied-ns h2{font-size:20px}.pied .pied-ns p{font-size:14px}.pied-ns button{grid-column:1/-1;margin-left:16px}}
@media(prefers-reduced-motion:reduce){.pied-ns-v .env{transition:none}}
"""
JS = """<script id="insc">(function(){var T=""" + json.dumps([PRESENTATION, CONDITIONS], ensure_ascii=False) + """;
function champ(b,W){var d=document.createElement('div'),h;d.setAttribute('aria-hidden','true');d.style.cssText='position:absolute;visibility:hidden;left:0;top:0;text-align:center;letter-spacing:0;font-family:system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif,"Apple Color Emoji","Segoe UI Emoji","Segoe UI Symbol"';
h=T.map(function(t,i){var p=document.createElement('div');p.textContent=t;p.style.cssText=i?'font-size:12px;line-height:16px;width:'+Math.min(W-24,360)+'px':'font-size:18px;line-height:23px;width:'+Math.min(W-24,370)+'px';d.appendChild(p);return p});
b.parentNode.appendChild(d);h=h.map(function(p){return p.offsetHeight});d.remove();return 352+(h[0]-h[1])/2}
function pose(b){var c=b.clientWidth,W=c>=380?380:340,k=Math.min(1,c/W),i=b.firstChild;if(!c)return;if(!i){i=document.createElement('iframe');i.src='""" + EMBED + """';i.title=b.getAttribute('aria-label');b.appendChild(i)}
i.style.width=W+'px';i.style.top=(21-champ(b,W))*k+'px';i.style.transform='scale('+k+') translateX(-50%)';b.style.height=76*k+'px'}
function tous(){document.querySelectorAll('.ns-f').forEach(function(b){if(b.firstChild)pose(b)})}
addEventListener('resize',tous);
var n=document.getElementById('news');if(n)new MutationObserver(function(){if(n.open)pose(n.querySelector('.ns-f'))}).observe(n,{attributes:true,attributeFilter:['open']});
})()</script>"""
