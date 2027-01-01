"""Page Sources : toutes les sources du site, rangées par sujet. Une source citée dans une page mais absente d'ici est
ajoutée à la fin (« Autres sources ») et signalée à la génération."""
import html, re
import entrees
e = lambda x: html.escape(x, quote=True)
# (morceau d'adresse, titre, éditeur, à quoi elle sert)
GROUPES = [
 ('cout', 'Dépenses publiques', [
  ('gov_10a_main', 'Dépenses et recettes publiques', 'Eurostat', 'Le total des dépenses, le déficit, et la nature des dépenses.'),
  ('statistiques/8988847', 'Dépenses publiques par fonction', 'Insee', 'La répartition entre protection sociale, santé, enseignement, défense, etc.'),
  ('statistiques/9164148', 'Les dépenses publiques par fonction en 2025', 'Insee Première n° 2140', 'Le total de 2025 et sa part du PIB, vérifiés à la source française.'),
  ('credit_impot_B2020', 'Enregistrement des crédits d’impôt', 'Insee', 'Pourquoi l’Insee et le gouvernement ne donnent pas le même total.'),
  ('statistiques/8732435', 'L’emploi dans la fonction publique en 2024', 'Insee Première n° 2094', 'Le nombre d’agents de l’État, des collectivités et des hôpitaux.'),
  ('statistiques/8997691', 'Le compte des administrations publiques en 2025', 'Insee Première n° 2106', 'Le montant de la dette en euros.'),
  ('le-budget-de-letat-en-2025', 'Le budget de l’État en 2025', 'Cour des comptes', 'Le déficit de l’État seul, et le suivi des avantages fiscaux.'),
  ('NEB-2026-Relations-collectivites', 'Relations avec les collectivités territoriales en 2025', 'Cour des comptes', 'Les transferts de l’État aux communes, départements et régions depuis 2021.'),
  ('r24-808-1-syn', 'Aides publiques aux entreprises', 'Sénat, commission d’enquête', 'Les deux estimations du total des aides en 2023, au sens large et au sens strict.'),
  ('file-download/34655', 'Loi de finances pour 2027', 'Journal officiel', 'Les crédits votés pour chaque programme de l’État, l’audiovisuel public, la presse et les chaînes parlementaires.'),
  ('JORFTEXT000055402447', 'Décret n° 2026-1365 du 30 décembre 2026', 'Journal officiel', 'Le ministre qui dispose de chaque programme du budget général en 2027.'),
  ('file-download/34342', 'Avantages fiscaux', 'Ministères économiques et financiers', 'Annexe au projet de loi de finances pour 2027 : nombre et coût des dépenses fiscales.'),
  ('gov_10dd_edpt1', 'Dette publique', 'Eurostat', 'La courbe de la dette, en part du PIB.'),
  ('nama_10_gdp', 'Produit intérieur brut', 'Eurostat', 'Pour rapporter les dépenses à la richesse produite.'),
  ('demo_pjan', 'Population', 'Eurostat', 'Pour les montants par habitant et par jour.')]),
 ('cout', 'Subventions', [
  ('plf-2027-pap-operateurs', 'Subventions aux opérateurs de l’État', 'Ministères économiques et financiers', 'Projet de loi de finances pour 2027 : montants votés pour 2026 et prévus pour 2027.'),
  ('effort-financier-etat-en-faveur-des-associations-pour-2025', 'Effort financier de l’État en faveur des associations', 'Ministère de l’Éducation nationale', 'Annexe jaune du projet de loi de finances pour 2027 : montants versés en 2025.'),
  ('aides-a-la-presse', 'Aides à la presse', 'Ministère de la Culture', 'Les aides individuelles reçues par chaque titre de presse.'),
  ('tableaux-des-titres-de-presse-aides-2023', 'Titres de presse aidés en 2023', 'Ministère de la Culture', 'Ce qui change dans le calcul en 2023, et le total de 2022 avec l’avantage postal.')]),
 ('medias', 'Médias', [
  ('l26-156-3191', 'Crédits de l’audiovisuel public et de la presse', 'Sénat, commission des finances', 'L’évolution du budget de l’audiovisuel public, de l’AFP, de la presse et des radios associatives.'),
  ('AVISANR5L17B1990', 'Avis sur TV5 Monde', 'Assemblée nationale', 'La part de la France dans le budget de TV5 Monde. Lien momentanément indisponible\u00a0: le site de l’Assemblée nationale ne répond pas (vérifié le 1er janvier 2027).'),
  ('a26-162-10', 'Rapport sur les chaînes parlementaires', 'Sénat', 'Le budget de LCP et de Public Sénat.'),
  ('laudiovisuel-public-en-france', 'L’audiovisuel public en France', 'Arcom', 'L’organisation de l’audiovisuel public.'),
  ('statemediamonitor', 'Arte France et groupement Arte', 'State Media Monitor', 'Le budget du groupement Arte et les versements français et allemand.'),
  ('results-2026-call', 'Appel paneuropéen 2026', 'Commission européenne', 'Les quatre projets retenus, dont ceux d’Euronews, et leur montant.'),
  ('four-media-consortia', 'ENTR et projets pour la jeunesse', 'Commission européenne', 'Les médias pour jeunes Européens financés par la Commission.'),
  ('multimedia-actions', 'Actions multimédias', 'Commission européenne', 'Le montant prévu pour 2026.'),
  ('financial-transparency-system', 'Système de transparence financière', 'Commission européenne', 'Les subventions reçues par chaque média depuis 2014 : Euronews, Arte, StreetPress, etc.'),
  ('rcr_euronews', 'Rapport sur Euronews', 'Cour des comptes européenne', 'Les sommes versées à Euronews de 2014 à 2018, pour vérifier le registre.'),
  ('eu-supports-two-media-consortia', 'Réseaux Sphera et ENTR', 'Commission européenne', 'La convention de 2022, avec StreetPress parmi les neuf médias.'),
  ('euronews.com/about', 'Actionnariat d’Euronews', 'Euronews', 'La liste des actionnaires et la part d’Alpac Capital.')]),
 ('taille', 'Organisation de l’État', [
  ('composition-du-gouvernement', 'Composition du gouvernement', 'info.gouv.fr', 'Les ministères et leurs titulaires.'),
  ('autorites-administratives-independantes', 'Autorités indépendantes', 'vie-publique.fr', 'La liste des autorités administratives et publiques indépendantes.')]),
]
GITHUB = 'https://github.com/lhumainfr/etat-tentaculaire'

def _ligne(u, t, ed, sert):
    return f'<li><a href="{e(u)}" target="_blank" rel="noopener"><span class="so-t"><b>{e(t)}</b>' + (f'<span>{e(sert)}</span>' if sert else '') + f'</span><em>{e(ed)}</em>{entrees.FLECHE}</a></li>'

def corps(liste, maj):
    urls = {}
    for u, t in liste: urls.setdefault(u, t)
    pris, out, n = set(), '', 0
    for coul, titre, lignes in GROUPES:
        li = ''
        for cle, t, ed, sert in lignes:
            u = [x for x in urls if cle in x]
            if not u: print('Sources : plus citée sur le site,', t); continue
            pris.update(u); li += _ligne(u[0], t, ed, sert); n += 1
        out += f'<section class="so"><h2><i class="so-i b-{coul}" aria-hidden="true">{entrees._IMG[coul]}</i>{e(titre)}</h2><ul>{li}</ul></section>'
    reste = [(u, t) for u, t in urls.items() if u not in pris and u != GITHUB]
    if reste:
        print('Sources : à décrire dans sources.py,', [t for _, t in reste])
        out += '<section class="so"><h2>Autres sources</h2><ul>' + ''.join(_ligne(u, re.sub('<[^>]+>', '', html.unescape(t)), '', '') for u, t in reste) + '</ul></section>'
    return (f'<h1>Sources</h1><p class="i">Les {n + len(reste)} sources utilisées sur ce site, et ce que chacune apporte. Dernière collecte des données : {maj}.</p>' + out
            + f'<section class="so so-g"><h2>Données et code du site</h2><p>Les fichiers de données et le code qui génère les pages sont publics. Chacun peut les vérifier.</p><a class="btn" href="{GITHUB}" target="_blank" rel="noopener">Voir sur GitHub</a></section>')

CSS = """
.so{margin:40px 0 0}.so h2{display:flex;align-items:center;gap:14px;margin:0 0 14px;padding:0;border:0;font-size:25px}
.so-i{--f:#d85a30;display:block;width:52px;height:52px;border-radius:14px;background:var(--f);overflow:hidden;padding:5px;flex-shrink:0}.so-i svg{display:block;width:100%;height:100%}.so-i.b-medias{--f:#2f2823}.so-i.b-cout{--f:#eeb04a}html[data-theme=sombre] .so-i.b-medias{--f:#40352e}
.so ul{list-style:none;margin:0;padding:0;background:var(--carte);border:1px solid var(--ligne);border-radius:16px;overflow:hidden}
.so li+li{border-top:1px solid var(--ligne2)}
.so li a{display:grid;grid-template-columns:1fr 190px 20px;align-items:center;gap:18px;padding:15px 20px;color:var(--ink);text-decoration:none;font:15px/1.4 Roboto,"Helvetica Neue",Arial,sans-serif;transition:background .2s}
.so li a:hover{background:var(--env)}.so li a:hover b{color:var(--acc)}.so li a:focus-visible{outline:3px solid var(--cor);outline-offset:-3px}
.so-t b{display:block;font:700 18px/1.25 "Source Serif 4",Georgia,serif}.so-t span{display:block;margin-top:3px;color:var(--gris)}
.so em{font-style:normal;font-size:14px;color:var(--note)}
.so li i{color:var(--note)}.so li i svg{display:block;width:20px;height:20px;transition:transform .35s cubic-bezier(.2,.8,.2,1)}.so li a:hover i{color:var(--acc)}.so li a:hover i svg{transform:translateX(3px)}
.so-g p{margin:0 0 16px;color:var(--tx)}
@media(max-width:700px){.so li a{grid-template-columns:1fr 20px;gap:4px 14px;padding:14px 16px}.so em{grid-row:2}.so li i{grid-row:1/3;grid-column:2}}
"""
