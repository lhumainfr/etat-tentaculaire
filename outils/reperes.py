"""Sections de la page Coût tirées de data/reperes.json (chiffres relevés à la main dans des documents officiels) :
total de l'argent public versé aux médias, autres chiffres qui circulent, avantages fiscaux."""
import json, html, pathlib
import graphes, europe, tableau
from accordeon import acc
R = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((R/'data/reperes.json').read_text(encoding='utf8'))
e = html.escape
def fr(x, d=1): return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',')
def lien(k): return f'<a href="{e(D[k]["url"])}" rel="noopener">{e(D[k]["titre"])}</a>'
def meur(x): return fr(x, 1) + ' M€'

def medias():
    """(organisme, M€) : chaque somme une seule fois. Crédits votés pour 2027, registre européen de la dernière année connue."""
    L = D['lfi_2027']; an = europe.D['fin']
    ue = sum(m['annees'].get(an, 0) for m in europe.D['medias'])/1e6
    return an, [('Audiovisuel public', L['avances_audiovisuel_eur']/1e6, 'France Télévisions, Radio France, France Médias Monde, Arte France, INA, TV5 Monde'),
                ('Presse, Agence France-Presse et radios associatives', L['programme_180_cp_eur']/1e6, 'Programme « Presse et médias » du ministère de la Culture'),
                ('Chaînes parlementaires', L['chaine_parlementaire_eur']/1e6, 'LCP et Public Sénat'),
                ('Commission européenne', ue, f'Euronews et médias français, subventions de {an}')]

def total_medias(hab):
    an, L = medias(); t = sum(l[1] for l in L); F = D['depenses_fiscales']
    h = (f'<p class="i">Environ <b>{fr(t/1000)} milliards d’euros</b> par an, soit {fr(t*1e6/hab, 0)} € par habitant. Ce sont les crédits votés pour 2027, et les subventions européennes de {an}, dernière année publiée. Sources : {lien("lfi_2027")} et <a href="{europe.REGISTRE}" rel="noopener">Système de transparence financière, Commission européenne</a>.</p>'
         + graphes.barres([(a, b, meur(b), c) for a, b, c in L])
         + '<h3>Chaque somme est comptée une seule fois</h3><p class="i">La part qu’Arte France verse au groupement Arte est déjà dans son budget. Les aides versées à chaque journal sont déjà dans la ligne « Presse ». Les enveloppes européennes ne sont pas ajoutées aux projets qu’elles financent.</p>'
         + f'<h3>Ce que ce total ne compte pas</h3><p class="i">La TVA à 2,1 % sur la presse ({fr(F["presse_tva_210_meur"], 0)} M€ de recettes en moins prévus pour 2027) et la TVA à 10 % sur les services de télévision ({fr(F["television_tva_10_meur"], 0)} M€), la publicité achetée par les administrations, les aides des collectivités et la part allemande d’Arte.</p>'
         + '<p class="avert">C’est un ordre de grandeur : les années diffèrent, Euronews est une chaîne européenne et non française, et l’Agence France-Presse reçoit une partie de cette somme en échange d’abonnements souscrits par l’État.</p>')
    return acc('total-medias', 'Le total de l’argent public versé aux médias', f'environ {fr(t/1000)} Md€ par an', h)

def autres_chiffres(co):
    L, C = D['lfi_2027'], D['cour_budget_2025']
    h = (f'<h3>{fr(co["depenses_meur"]/1000, 0)} ou {fr(L["depense_2025_hors_credits_impot_mdeur"], 0)} milliards d’euros de dépenses ?</h3>'
         f'<p class="i">L’Insee compte {fr(co["depenses_meur"]/1000, 0)} Md€ pour {co["annee"]}, soit {fr(co["part_pib"])} % du PIB : {lien("insee_fonctions")}. Le gouvernement écrit {fr(L["depense_2025_hors_credits_impot_mdeur"], 0)} Md€, soit {fr(L["part_pib_2025_hors_credits_impot"])} %, dans la {lien("lfi_2027")}, parce qu’il retire les crédits d’impôt. L’Insee, lui, compte comme une dépense les crédits d’impôt que l’État rembourse même à ceux qui ne paient pas d’impôt : {lien("insee_credits_impot")}. Ce site suit l’Insee.</p>'
         f'<h3>{fr(-co["solde_meur"]/1000, 0)} ou {fr(C["deficit_budgetaire_mdeur"], 0)} milliards d’euros de déficit ?</h3>'
         f'<p class="i">Le déficit de {fr(-co["solde_meur"]/1000, 1)} Md€ est celui de toutes les administrations : État, collectivités et Sécurité sociale. L’État seul a un déficit de {fr(C["deficit_budgetaire_mdeur"])} Md€ dans son budget, ou de {fr(C["deficit_comptabilite_nationale_mdeur"])} Md€ avec les règles de la comptabilité nationale. Source : {lien("cour_budget_2025")}.</p>'
         f'<h3>Des comptes provisoires, pas des prévisions</h3><p class="i">L’année {co["annee"]} est terminée et ses comptes sont publiés. Ils restent provisoires : l’Insee les révise quand il reçoit des données plus complètes.</p>')
    return acc('autres-chiffres', 'Pourquoi d’autres chiffres circulent', f'{fr(co["depenses_meur"]/1000, 0)} ou {fr(L["depense_2025_hors_credits_impot_mdeur"], 0)} Md€', h)

def avantages():
    F, C = D['depenses_fiscales'], D['cour_budget_2025']; T = F['total_meur']
    h = (f'<p class="i">L’État aide aussi sans verser de subvention : il réduit l’impôt de certains ménages, de certaines entreprises ou de certains secteurs. Le budget appelle cela des « dépenses fiscales ». Il en recense {F["nombre"]}, pour {fr(T["2027"]/1000)} Md€ prévus en 2027, après {fr(T["2025"]/1000)} Md€ en 2025. Source : {lien("depenses_fiscales")}.</p>'
         + graphes.barres([(a, b, fr(b/1000) + ' Md€') for a, b in F['top_2027_meur']], 'Les dix avantages fiscaux les plus coûteux, prévision pour 2027')
         + f'<h3>Un coût moins connu que celui des subventions</h3><p class="i">Sur les {C["depenses_fiscales_recensees"]} avantages recensés en 2025, {C["sans_cout_pct"]} % n’avaient pas de coût connu. Pour {C["beneficiaires_inconnus_pct"]} %, le nombre de bénéficiaires était inconnu. Source : {lien("cour_budget_2025")}.</p>'
         + '<p class="avert">Cette somme ne s’ajoute pas au total des dépenses publiques. Les crédits d’impôt remboursables y sont déjà comptés ; les autres avantages sont des recettes en moins.</p>')
    return acc('avantages-fiscaux', 'Avantages fiscaux', f'{fr(T["2027"]/1000)} Md€ prévus pour 2027', h)

def note_presse(pr):
    P = D['presse_2022']; A = {l['annee']: l for l in pr['par_annee']}; m = lambda x: fr(x/1e6, 1) + ' M€'
    return (f'<h3>Pourquoi le total double en 2023</h3><p class="i">Surtout parce que le ministère a changé ce qu’il compte. Jusqu’en 2022, le tarif postal réduit de la presse n’était pas dans ce tableau. En 2023, il est remplacé par une aide versée aux journaux, qui y figure : {m(P["aide_exemplaire_poste_2023_eur"])}. En ajoutant l’avantage postal à 2022, on obtient {m(P["total_2022_avec_avantage_postal_eur"])}, et non {m(A["2022"]["euros"])} : la hausse réelle est de {fr((A["2023"]["euros"]/P["total_2022_avec_avantage_postal_eur"]-1)*100, 0)} %. Elle vient d’une aide exceptionnelle de {m(P["aide_papier_2023_eur"])}, créée en 2023 face à la hausse du prix du papier : sans elle, le total aurait baissé.</p>'
            f'<p class="i">Le nombre de bénéficiaires passe de {A["2022"]["beneficiaires"]} à {A["2023"]["beneficiaires"]} pour les mêmes raisons : {P["titres_papier_sans_aide_en_2022"]} titres aidés pour le papier ne recevaient aucune aide directe en 2022. Source : <a href="{e(P["url"])}" rel="noopener">{e(P["titre"])}</a>.</p>')

def agents(remuneration_meur, annee):
    """Effectifs de la fonction publique, sous la rémunération des agents (section « nature »)."""
    F = D['insee_effectifs']; T = F['total']; an = F['annee']; nb = lambda x: f'{x:,}'.replace(',', '\u202f')
    assert sum(v[1] for v in F['versants']) == T
    col = lambda v, n, x, note=None: {'v': e(v), 'note': note, 'n': nb(n), 'p': fr(n/T*100) + '\u00a0%', 'a': f'Fin {an}', 's': lien('insee_effectifs'), 'variante': x}
    return (f'<h3 id="agents">Combien d’agents publics ?</h3><p class="i">Au 31 décembre {an}, la fonction publique emploie <b>{fr(T/1e6)} millions d’agents</b>, contrats aidés compris, en France hors Mayotte. Source : {lien("insee_effectifs")}, L’emploi dans la fonction publique en {an}.</p>'
            + tableau.tableau([tableau.col('v', 'Fonction publique'), tableau.col('n', 'Agents', 'num'), tableau.col('p', 'Part', 'num'), tableau.col('a', 'Année', 'meta'), tableau.col('s', 'Source', 'meta')],
                [col(v, n, None, note) for v, n, note in F['versants']] + [col('Ensemble de la fonction publique', T, 'env')], etiquettes=True)
            + f'<p class="avert">Ces effectifs ne se divisent pas avec les {fr(remuneration_meur/1000)} Md€ de rémunération ci-dessus pour obtenir un salaire moyen : ce montant porte sur {annee}, comprend les cotisations de l’employeur et couvre toutes les administrations publiques, pas seulement la fonction publique.</p>')
