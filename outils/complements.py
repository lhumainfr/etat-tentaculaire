"""Sections de la page Coût tirées de data/complements.json : crédits 2027 par ministre, transferts aux collectivités, aides aux
entreprises. Chiffres relevés dans la loi de finances, le décret de répartition, la Cour des comptes et le Sénat, et contrôlés le
1er janvier 2027 contre ces documents (les 131 programmes, montants et ministres)."""
import json, html, pathlib, re
import graphes, tableau, reperes
import accordeon
R = pathlib.Path(__file__).resolve().parent.parent
C = json.loads((R/'data/complements.json').read_text(encoding='utf8'))
e = lambda x: html.escape(x.replace("'", '’'), quote=True)
def fr(x, d=1): return f'{x:,.{d}f}'.replace(',', '\u202f').replace('.', ',')
LFI = reperes.lien('lfi_2027')
def lien(k, t): return f'<a href="{html.escape(C["sources"][k]["url"])}" rel="noopener">{t}</a>'
def acc(i, titre, resume, corps): return accordeon.acc(i, titre, resume, re.sub(r' ([:?;])(?= |<)', '\u00a0\\1', corps))
def mde(x, d=2): return fr(x/1e9, d) + ' Md€'

CSS = '._ch.ae-tot{grid-template-columns:1fr 1fr}._ch.ae-tot div:first-child{grid-column:auto}@media(max-width:600px){._ch.ae-tot{grid-template-columns:1fr}}'

# --- Crédits 2027 par ministre ---
COURT = {'action et des comptes': 'Action et comptes publics', 'économie': 'Économie, finances, industrie, énergie', 'éducation': 'Éducation nationale',
         'armées': 'Armées et anciens combattants', 'intérieur': 'Intérieur', 'travail': 'Travail et solidarités', 'enseignement sup': 'Enseignement supérieur et recherche',
         'ville': 'Ville et logement', 'santé': 'Santé, familles, autonomie, handicap', 'sceaux': 'Justice'}
def court(n): return next(v for k, v in COURT.items() if k in n)

def ministres():
    B = C['budget_ministres_2027']; M = B['ministres']; HORS = 'credits_hors_remboursements_degrevements_cp_eur'
    progs = {int(p['numero']): p for m in B['missions'] for p in m['programmes']}
    hors = sum(m[HORS] for m in M); rd = B['total_cp_eur'] - hors
    assert sum(m['cp_eur'] for m in M) == B['total_cp_eur'] and rd == progs[200]['cp_eur'] + progs[201]['cp_eur'] and len(progs) == 131
    acp = next(m for m in M if 'comptes publics' in m['ministre']); eco = next(m for m in M if 'économie' in m['ministre'])
    src = f'{LFI}, état B, et {lien("decret-2026-1365", "décret n° 2026-1365 du 30 décembre 2026")}'
    tab = tableau.tableau([tableau.col('n', 'Ministre'), tableau.col('c', 'Crédits de paiement 2027', 'num'), tableau.col('h', 'Hors remboursements et dégrèvements', 'num'), tableau.col('p', 'Programmes', 'num')],
        [{'n': e(m['ministre']), 'c': mde(m['cp_eur']), 'h': mde(m[HORS]), 'p': str(m['nb_programmes'])} for m in M]
        + [{'n': 'Total du budget général', 'c': mde(B['total_cp_eur']), 'h': mde(hors), 'p': str(len(progs)), 'variante': 'env'}], etiquettes=True)
    h = (f'<p class="i">La loi de finances pour 2027 ouvre <b>{mde(B["total_cp_eur"])}</b> de crédits de paiement dans le budget général de l’État. Un décret désigne le ministre qui dispose de chaque programme. Ce sont des <b>crédits votés</b>, pas des dépenses réalisées : ils fixent ce que chaque ministre peut payer en 2027. Source : {src}.</p>'
         + graphes.barres([(court(m['ministre']), m[HORS], mde(m[HORS])) for m in sorted(M, key=lambda m: -m[HORS])[:10]], 'Les dix ministres aux crédits les plus élevés en 2027, hors remboursements et dégrèvements')
         + f'<h3>Pourquoi deux colonnes ?</h3><p class="i">La mission «\u00a0Remboursements et dégrèvements\u00a0» compte {mde(rd)} en 2027. C’est l’impôt que l’État rend ou auquel il renonce : trop-perçus, remboursements de TVA aux entreprises, crédits d’impôt. Elle est confiée au ministre de l’action et des comptes publics, dont elle gonfle les crédits : {mde(acp["cp_eur"])} avec elle, {mde(acp[HORS])} sans elle.</p>'
         + f'<p class="i">Chez le ministre de l’économie, {mde(progs[117]["cp_eur"])} sur {mde(eco["cp_eur"])} servent à la dette de l’État.</p>'
         + tab + f'<p class="i">Année : 2027. Source : {src}. Les totaux sont des additions faites à partir de ces deux textes. <a href="/data/budget-2027-programmes.csv" download>Télécharger le détail des {len(progs)} programmes (CSV)</a>.</p>'
         + '<p class="avert">Ce tableau couvre uniquement le budget général de l’État. Il ne contient ni la Sécurité sociale, ni les budgets annexes, ni les comptes spéciaux (dont l’audiovisuel public), ni les prélèvements sur recettes versés aux collectivités et à l’Union européenne. Il ne se compare donc pas au total des dépenses publiques en haut de cette page. La loi vote aussi des autorisations d’engagement, qui permettent de signer des dépenses payées plus tard : elles ne s’additionnent jamais aux crédits de paiement.</p>')
    return acc('ministres', 'Crédits 2027 par ministre', f'{mde(B["total_cp_eur"], 1)} votés, dont {mde(hors, 1)} hors remboursements d’impôts', h)

# --- Transferts aux collectivités ---
def mm(x): return fr(x, 0) + '\u00a0M€'
def collectivites():
    T = C['transferts_collectivites']; S = T['serie']; V = T['tva_2025']; P = T['composition_2025_pct']; B = T['budget_2027_elements_partiels']
    der, pre, avant = S[-1], S[0], S[-2]; tot = der['total_transferts_meur']; tva = der['tva_transferee_meur']
    assert sum(x['montant_meur'] for x in V) == tva and round(sum(x['part'] for x in P), 1) == 100
    comp = V[0]['montant_meur'] + V[1]['montant_meur']; assert round(comp/tot*100, 1) == P[-1]['part']
    cour = lien('ccomptes-2025', 'Cour des comptes, Relations avec les collectivités territoriales en 2025')
    an = str(der['annee'])
    h = (f'<p class="i">En {an}, l’État a transféré <b>{mm(tot)}</b> aux communes, aux départements, aux régions et à leurs groupements, soit {fr(tot/1000)} Md€. C’est {fr((tot/pre["total_transferts_meur"]-1)*100)} % de plus qu’en {pre["annee"]}, sans tenir compte de l’inflation. Les données de {an} sont provisoires. Source : {cour}, pages 60 à 62 et 66.</p>'
         + graphes.colonnes([(str(l['annee']), l['total_transferts_meur'], fr(l['total_transferts_meur']/1000) + '\u00a0Md€') for l in S], f'Transferts de l’État aux collectivités, de {pre["annee"]} à {an}')
         + tableau.tableau([tableau.col('a', 'Année'), tableau.col('t', 'Total des transferts', 'num'), tableau.col('v', 'Dont TVA transférée', 'num'), tableau.col('p', 'Part de la TVA', 'num')],
             [{'a': str(l['annee']) + (' (provisoire)' if l is der else ''), 't': mm(l['total_transferts_meur']), 'v': mm(l['tva_transferee_meur']), 'p': fr(l['tva_transferee_meur']/l['total_transferts_meur']*100) + ' %'} for l in S], etiquettes=True)
         + f'<p class="i">Source : {cour}, tableau n° 15, page 66. Montants en crédits de paiement.</p>'
         + graphes.empile([(x['nom'], x['part'], fr(x['part']) + ' %') for x in P], f'De quoi se composent les transferts de {an}', 100)
         + f'<p class="i">Les concours financiers sont surtout des dotations prélevées sur les recettes de l’État. La fiscalité transférée est faite d’impôts que l’État laisse aux collectivités, par exemple une part des taxes sur l’énergie. Source : {cour}, graphique n° 12, page 62.</p>'
         + f'<h3>La TVA transférée en {an}</h3><p class="i">L’État a supprimé des impôts locaux et verse à la place une part de la TVA. Les deux premières lignes font ensemble {mm(comp)} : ce sont les {fr(P[-1]["part"])} % de fractions de TVA de compensation du graphique. Les deux autres y sont comptées dans les concours financiers.</p>'
         + tableau.tableau([tableau.col('n', 'Fraction de TVA'), tableau.col('m', f'Montant {an}', 'num')],
             [{'n': e(x['nom']), 'm': mm(x['montant_meur'])} for x in V] + [{'n': 'Total de la TVA transférée', 'm': mm(tva), 'variante': 'env'}])
         + f'<p class="i">Source : {cour}, tableau n° 15, page 66, données provisoires.</p>'
         + f'<h3>À part : ce que prévoit la loi de finances pour {B["annee"]}</h3><p class="i">Ces deux montants sont votés pour {B["annee"]}, et non constatés. Ils ne forment qu’une partie des transferts : ils ne se comparent pas au total de {an} et ne s’y ajoutent pas.</p>'
         + tableau.tableau([tableau.col('n', 'Élément'), tableau.col('m', 'Montant', 'num'), tableau.col('a', 'Année', 'meta'), tableau.col('s', 'Source', 'meta')],
             [{'n': 'Prélèvements sur les recettes de l’État au profit des collectivités', 'm': mde(B['prelevements_sur_recettes_collectivites_eur']), 'a': str(B['annee']), 's': LFI + ', état A'},
              {'n': 'Crédits de la mission «\u00a0Relations avec les collectivités territoriales\u00a0»', 'm': mde(B['mission_relations_collectivites_cp_eur']), 'a': str(B['annee']), 's': LFI + ', état B'}])
         + '<p class="avert">Ces transferts ne s’ajoutent pas au total des dépenses publiques : les collectivités dépensent cet argent, et leurs dépenses sont déjà dans ce total. Les compter en plus reviendrait à compter deux fois la même somme.</p>')
    return acc('collectivites', 'Transferts de l’État aux collectivités', f'{fr(tot/1000)} Md€ en {an}, données provisoires', h)

# --- Aides aux entreprises ---
def entreprises():
    A = C['aides_entreprises']; K = A['composition_sens_large']; L, S, an = A['sens_large_minimum'], A['sens_strict'], str(A['annee'])
    assert sum(x['montant'] for x in K) == L
    sen = lien('senat-aides', 'Sénat, synthèse de la commission d’enquête sur les aides publiques aux entreprises')
    md = lambda x: fr(x, 0) + ' Md€'
    NOTE = {'Dépenses': 'Impôts réduits ou supprimés pour les entreprises', 'Allègements': 'Cotisations en moins pour les employeurs',
            'Interventions': 'Dont des prêts et des garanties', 'Subventions': 'Sommes versées directement'}
    note = lambda n: next(v for k, v in NOTE.items() if n.startswith(k))
    nom = lambda n: n.replace("'", '’')
    K = sorted(K, key=lambda x: -x['montant'])
    h = (f'<p class="i">Faute de total officiel à jour, une commission d’enquête du Sénat a estimé elle-même les aides publiques aux entreprises pour {an}, avec deux définitions. Elle parle elle-même d’un <b>ordre de grandeur</b>, car certaines informations manquent. Source : {sen}, pages 7 et 8.</p>'
         + f'<div class="_ch ae-tot"><div><b>au moins {md(L)}</b><span>au sens large, en {an}</span></div><div><b>{md(S)}</b><span>au sens strict, en {an}</span></div></div>'
         + f'<p class="i">Le sens strict retire trois choses : les interventions de Bpifrance, les avantages fiscaux que l’administration ne classe plus parmi les dépenses fiscales (dits « déclassés »), et les avantages fiscaux sur la TVA.</p>'
         + graphes.barres([(nom(x['nom']), x['montant'], md(x['montant']), note(x['nom'])) for x in K], f'Les quatre composantes au sens large, en {an}')
         + tableau.tableau([tableau.col('n', 'Composante'), tableau.col('m', 'Montant', 'num'), tableau.col('a', 'Année', 'meta'), tableau.col('s', 'Source', 'meta')],
             [{'n': e(x['nom']), 'm': md(x['montant']), 'a': an, 's': lien('senat-aides', 'Sénat') + ', page 8'} for x in K]
             + [{'n': 'Total au sens large', 'm': 'au moins ' + md(L), 'a': an, 's': lien('senat-aides', 'Sénat') + ', page 7', 'variante': 'env'},
                {'n': 'Total au sens strict', 'm': md(S), 'a': an, 's': lien('senat-aides', 'Sénat') + ', page 8', 'variante': 'env'}])
         + '<h3>Ce ne sont pas seulement des versements</h3><p class="i">Les exonérations fiscales et les allègements de cotisations sont des recettes en moins. Bpifrance accorde aussi des prêts, qui doivent être remboursés, et des garanties, qui ne coûtent que si l’entreprise ne paie pas. Les subventions, elles, sont de l’argent versé.</p>'
         + '<h3>Ce que l’estimation ne compte pas</h3><p class="i">Les aides des régions, des communes et de leurs groupements, celles de l’Union européenne, et les sommes versées à des entreprises en échange d’un service public.</p>'
         + '<h3>Une estimation du Sénat, pas un total vérifié</h3><p class="i">Ce site reprend ces chiffres en les attribuant au Sénat. Il n’a pas vérifié chaque aide ligne par ligne. Le registre des aides de minimis, tenu par les ministères économiques et financiers, ne recense qu’une partie des aides.</p>'
         + '<p class="avert">Ces montants ne s’ajoutent pas aux dépenses publiques en haut de cette page : les subventions et les crédits d’impôt remboursables y sont déjà comptés, et les autres baisses d’impôts ou de cotisations sont des recettes en moins. Ils ne s’ajoutent pas non plus aux avantages fiscaux présentés plus haut, qui en recoupent une partie.</p>')
    return acc('aides-entreprises', 'Aides publiques aux entreprises', f'{fr(S, 0)} ou {md(L)} en {an}, selon le Sénat', h)
