"""Page À propos : ce que contient le site, qui le fait, d'où viennent les chiffres, puis les questions fréquentes."""
import entrees
from accordeon import acc
GITHUB = 'https://github.com/lhumainfr/etat-tentaculaire'
def ext(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def corps(n, maj):
    faq = [
     ('faq-etat', 'Que veut dire « l’État » sur ce site ?', 'Dans <a href="../taille/">Taille de l’État</a>, c’est l’organigramme public au sens large : ministères, justice, armées, autorités indépendantes, collectivités, agences, entreprises et médias publics. Dans <a href="../cout/">Coût de l’État</a>, ce sont les administrations publiques au sens d’Eurostat : l’État, les collectivités et la Sécurité sociale. Ce périmètre permet de comparer la France aux autres pays européens.'),
     ('faq-pieuvre', 'Pourquoi une pieuvre ?', 'Parce que l’organigramme a une tête et des bras qui se ramifient. La pieuvre permet de partir du centre et de suivre un bras jusqu’à sa dernière case.'),
     ('faq-habitant', 'Le montant par habitant, est-ce ce que je paie ?', 'Non. C’est une dépense totale divisée par le nombre d’habitants, enfants compris. Certains paient plus, d’autres moins, et une partie est financée par l’emprunt.'),
     ('faq-total', 'Pourquoi certains montants ne s’additionnent-ils pas ?', 'Parce que l’argent passe d’un organisme à l’autre. Arte France, par exemple, reverse une partie de son budget au groupement européen Arte : additionner les deux compterait la même somme deux fois. Quand c’est le cas, la page le dit.'),
     ('faq-annees', 'Pourquoi les années diffèrent-elles ?', 'Chaque administration publie à son rythme. Le total des dépenses est connu avant leur détail par domaine, et le détail des subventions arrive encore plus tard. L’année est toujours écrite à côté du montant.'),
     ('faq-medias', 'Un média subventionné est-il un média d’État ?', 'Non. Un média d’État appartient à l’État, ou ses dirigeants sont nommés par une autorité publique. Un média subventionné est un organisme distinct, qui reçoit de l’argent public. Le site les présente dans deux familles séparées.'),
     ('faq-europe', 'L’Union européenne finance-t-elle des médias français ?', 'Oui. La Commission européenne publie la liste de ses subventions. On y trouve par exemple StreetPress, membre du réseau Sphera, l’Agence France-Presse ou des journaux régionaux. Le détail est dans <a href="../cout/#europe-medias">Coût de l’État</a>.'),
     ('faq-maj', 'Quand les données sont-elles mises à jour ?', f'Il n’y a pas de calendrier fixe : les données sont collectées de nouveau quand les sources publient. La dernière collecte date du {maj}.'),
     ('faq-vie', 'Le site me suit-il ?', 'Non. Il ne mesure pas l’audience, et vos choix d’apparence, de langue et d’affichage restent dans votre navigateur. Seul le formulaire de la newsletter, chargé quand vous ouvrez la fenêtre d’inscription, vient de Substack, qui dépose ses propres cookies.')]
    return (f'<div class="ap-h"><div><h1>À propos</h1><p>Ce site montre de quoi l’État est fait, quels médias il finance et ce que tout cela coûte. Il réunit {n} cases d’organigramme et des milliers de lignes budgétaires, tirées de données publiques.</p></div><div class="ap-v b-a-propos" aria-hidden="true">{entrees._IMG["a-propos"]}</div></div>'
      '<div class="ap-g">'
      f'<section><h2>Qui le fait</h2><p>Le site est proposé par {ext("https://www.lhumain.info", "L’humain")}, journal indépendant uniquement numérique, fondé et écrit par Mehmet C. L’humain publie aussi {ext("https://europaefilius.lhumain.info/", "Europae Filius")}, un atlas de la civilisation européenne.</p></section>'
      '<section><h2>D’où viennent les chiffres</h2><p>D’Eurostat, des ministères, du Sénat, de l’Assemblée nationale et de la Commission européenne. Chaque montant est donné avec son année et sa source. Les 24 sources sont décrites dans la page <a href="../sources/">Sources</a>.</p></section>'.replace('Les 24 sources', 'Toutes les sources')
      + '<section><h2>Comment ils sont traités</h2><p>Un programme télécharge les fichiers officiels et en tire les pages. Les seuls calculs sont des totaux, des parts et des divisions par le nombre d’habitants. Les catégories décrivent une fonction ou un domaine, sans juger de leur utilité.</p></section>'
      '<section><h2>Ce qui manque encore</h2><p>Les aides aux entreprises, les transferts de l’État aux collectivités et le budget de chaque ministère. Ils seront ajoutés quand les montants auront été vérifiés.</p></section></div>'
      f'<section class="ap-e"><div><h2>Une erreur, un oubli ?</h2><p>Signalez-les sur GitHub, où les données et le code sont publics. Indiquez la page, le chiffre et, si possible, la source qui le corrige.</p></div><a class="btn" href="{GITHUB}/issues" target="_blank" rel="noopener">Signaler une erreur</a></section>'
      '<h2 class="ap-f" id="faq">Questions fréquentes</h2>' + ''.join(acc(i, q, '', f'<p>{r}</p>') for i, q, r in faq)
      + f'<section class="ap-m" id="mentions"><h2>Mentions légales</h2><p>Ce site est édité par L’humain. L’éditeur, le directeur de la publication, le contact, les conditions d’utilisation et la politique de confidentialité sont indiqués sur {ext("https://www.lhumain.info/about#§mentions-legales", "le site de L’humain")}.</p><p>Seul l’hébergement est différent : ce site est hébergé par GitHub Pages, un service de GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.</p></section>')
CSS = """
.ap-h{display:grid;grid-template-columns:1fr 380px;gap:44px;align-items:center;margin:34px 0 40px}
.ap-h h1{font-size:clamp(40px,6vw,68px);line-height:1;letter-spacing:-.025em;margin:0 0 16px}.ap-h p{margin:0;font-size:19px;line-height:1.5;color:var(--gris);max-width:32em}
.ap-v{position:relative;height:260px;border-radius:20px;overflow:hidden;background:var(--f)}.ap-v>svg{position:absolute;left:0;top:18px;width:100%;height:calc(100% - 66px)}.ap-v.b-a-propos::after{height:68px}
.ap-g{display:grid;grid-template-columns:1fr 1fr;gap:34px 56px}.ap-g h2{margin:0 0 8px;font-size:25px;line-height:1.2}.ap-g p{margin:0;color:var(--tx)}
.ap-e{display:flex;align-items:center;justify-content:space-between;gap:20px 40px;margin:44px 0 0;padding:26px 28px;border-radius:20px;background:var(--soft)}.ap-e h2{margin:0 0 6px;font-size:25px}.ap-e p{margin:0;color:var(--tx);max-width:36em}.ap-e .btn{flex-shrink:0}
.ap-f{margin:56px 0 14px;font-size:clamp(28px,3.6vw,38px);letter-spacing:-.02em}
.ap-m{margin:52px 0 0;scroll-margin-top:90px}.ap-m h2{margin:0 0 8px;font-size:25px}.ap-m p{margin:0 0 10px;max-width:42em;color:var(--tx)}
.acc .ab>p:only-child{margin:16px 0 0;max-width:42em;color:var(--tx)}
@media(max-width:820px){.ap-h{grid-template-columns:1fr;gap:24px;margin:26px 0 34px}.ap-v{height:210px}.ap-g{grid-template-columns:1fr;gap:26px}.ap-e{flex-direction:column;align-items:flex-start;padding:22px 20px}}
"""
