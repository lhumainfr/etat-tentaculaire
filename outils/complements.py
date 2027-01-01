"""Sections de la page Coût tirées de data/complements.json : crédits 2027 par ministre, transferts aux collectivités, aides aux
entreprises. Chiffres relevés dans la loi de finances, le décret de répartition, la Cour des comptes et le Sénat, et contrôlés le
1er janvier 2027 contre ces documents (les 131 programmes, montants et ministres)."""
import json, html, pathlib
import graphes, tableau, reperes
from accordeon import acc
R = pathlib.Path(__file__).resolve().parent.parent
C = json.loads((R/'data/complements.json').read_text(encoding='utf8'))
e = lambda x: html.escape(x.replace("'", '’'), quote=True)
fr = reperes.fr
LFI = reperes.lien('lfi_2027')
def lien(k, t): return f'<a href="{html.escape(C["sources"][k]["url"])}" rel="noopener">{t}</a>'
def mde(x, d=2): return fr(x/1e9, d) + ' Md€'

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
         + f'<h3>Pourquoi deux colonnes ?</h3><p class="i">La mission « Remboursements et dégrèvements » compte {mde(rd)} en 2027. C’est l’impôt que l’État rend ou auquel il renonce : trop-perçus, remboursements de TVA aux entreprises, crédits d’impôt. Elle est confiée au ministre de l’action et des comptes publics, dont elle gonfle les crédits : {mde(acp["cp_eur"])} avec elle, {mde(acp[HORS])} sans elle.</p>'
         + f'<p class="i">Chez le ministre de l’économie, {mde(progs[117]["cp_eur"])} sur {mde(eco["cp_eur"])} servent à la dette de l’État.</p>'
         + tab + f'<p class="i">Année : 2027. Source : {src}. Les totaux sont des additions faites à partir de ces deux textes. <a href="/data/budget-2027-programmes.csv" download>Télécharger le détail des {len(progs)} programmes (CSV)</a>.</p>'
         + '<p class="avert">Ce tableau couvre uniquement le budget général de l’État. Il ne contient ni la Sécurité sociale, ni les budgets annexes, ni les comptes spéciaux (dont l’audiovisuel public), ni les prélèvements sur recettes versés aux collectivités et à l’Union européenne. Il ne se compare donc pas au total des dépenses publiques en haut de cette page. La loi vote aussi des autorisations d’engagement, qui permettent de signer des dépenses payées plus tard : elles ne s’additionnent jamais aux crédits de paiement.</p>')
    return acc('ministres', 'Crédits 2027 par ministre', f'{mde(B["total_cp_eur"], 1)} votés, dont {mde(hors, 1)} hors remboursements d’impôts', h)
