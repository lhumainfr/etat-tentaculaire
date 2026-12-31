#!/usr/bin/env python3
"""Télécharge les données publiques officielles et écrit data/presse.json et data/cout.json (valeurs recalculées à la source).
Sources : ministère de la Culture (data.gouv.fr) pour les aides à la presse ; Eurostat pour le coût des administrations publiques.
Usage : python3 outils/collecte.py   (réseau requis). Chaque fichier garde l'URL, la date de collecte et la date de mise à jour de la source."""
import csv, io, json, collections, datetime, urllib.request, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
AUJ = datetime.date.today().isoformat()
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'etat-tentaculaire-collecte'}), timeout=60) as r:
        return r.read()

# ---------- Aides à la presse (ministère de la Culture) ----------
URL_TITRES = 'https://static.data.gouv.fr/resources/aides-a-la-presse-classement-des-titres-de-presse-aides/20250827-130747/aides-a-la-presse-classement-des-titres-de-presse-aides.csv'
PAGE_TITRES = 'https://www.data.gouv.fr/datasets/aides-a-la-presse-classement-des-titres-de-presse-aides'
rows = list(csv.DictReader(io.StringIO(get(URL_TITRES).decode('utf-8-sig')), delimiter=';'))
def champ(prefixe): return [k for k in rows[0] if k.strip().startswith(prefixe)][0]
def num(x):
    try: return float(x.replace(',', '.').replace(' ', '')) if x and x.strip() else 0.0
    except ValueError: return 0.0
K_TOT = champ('Total des aides'); K_DIR = champ('Aides directes'); K_FIL = champ('Aide filière'); K_PAP = champ('Aide exceptionnelle papier')
K_MOD = champ('Aide à la modernisation'); K_EXC = champ('Aide exceptionnelle au bénéfice de certains'); K_ULT = champ('Aide exceptionnelle au bénéfice des titres')
par_an, nb_an = collections.defaultdict(float), collections.Counter()
types_an = collections.defaultdict(lambda: collections.defaultdict(float))
cumul = collections.defaultdict(float); an23 = collections.defaultdict(float)
for r in rows:
    a = r['Année'].strip(); t = num(r[K_TOT]); nom = r['Bénéficiaires'].strip()
    par_an[a] += t; nb_an[a] += 1; cumul[nom] += t
    if a == '2023': an23[nom] += t
    for lib, k in (('Aides directes', K_DIR), ('Aide à la distribution (filière)', K_FIL), ('Aide exceptionnelle papier', K_PAP),
                   ('Modernisation sociale', K_MOD), ('Aide exceptionnelle à certains éditeurs', K_EXC), ('Aide exceptionnelle titres ultramarins', K_ULT)):
        types_an[a][lib] += num(r[k])
def top(d, n): return [{'titre': k, 'euros': round(v)} for k, v in sorted(d.items(), key=lambda x: -x[1])[:n]]
presse = {
 'source': {'titre': 'Aides à la presse : classement des titres de presse aidés, ministère de la Culture', 'url': PAGE_TITRES, 'fichier': URL_TITRES,
            'collecte': AUJ, 'licence': 'Licence Ouverte (Etalab)', 'couverture': '2015 à 2023'},
 'par_annee': [{'annee': a, 'euros': round(par_an[a]), 'beneficiaires': nb_an[a]} for a in sorted(par_an)],
 'types_2023': [{'type': k, 'euros': round(v)} for k, v in types_an['2023'].items()],
 'top_cumul_2015_2023': top(cumul, 10), 'top_2023': top(an23, 10),
}
(R/'data/presse.json').write_text(json.dumps(presse, ensure_ascii=False, indent=1), encoding='utf8')

# ---------- Coût des administrations publiques (Eurostat) ----------
B = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/'
def eurostat(dataset, params):
    d = json.loads(get(B + dataset + '?format=JSON&lang=EN&' + params))
    ids, size = d['id'], d['size']; dims = {k: list(d['dimension'][k]['category']['index']) for k in ids}
    out = {}
    for key, val in d['value'].items():
        idx = int(key); c = {}
        for k, sz in reversed(list(zip(ids, size))): c[k] = dims[k][idx % sz]; idx //= sz
        out[tuple(c[k] for k in ids)] = (c, val)
    return d['updated'], [(c, v) for c, v in out.values()]
upd1, main = eurostat('gov_10a_main', 'unit=MIO_EUR&sector=S13&na_item=TE&na_item=TR&na_item=B9&geo=FR&sinceTimePeriod=2023')
upd2, gdp = eurostat('nama_10_gdp', 'unit=CP_MEUR&na_item=B1GQ&geo=FR&sinceTimePeriod=2023')
upd3, pop = eurostat('demo_pjan', 'age=TOTAL&sex=T&geo=FR&sinceTimePeriod=2024')
upd4, cof = eurostat('gov_10a_exp', 'unit=MIO_EUR&sector=S13&na_item=TE&geo=FR&sinceTimePeriod=2023&' + '&'.join('cofog99=' + c for c in ['TOTAL'] + ['GF%02d' % i for i in range(1, 11)]))
pays = ['FR', 'DE', 'IT', 'ES', 'NL', 'SE', 'BE', 'EU27_2020']
upd5, cmp_ = eurostat('gov_10a_main', 'unit=PC_GDP&sector=S13&na_item=TE&sinceTimePeriod=2025&' + '&'.join('geo=' + g for g in pays))
def val(lst, **kw):
    for c, v in lst:
        if all(c.get(k) == x for k, x in kw.items()): return v
an = max(c['time'] for c, v in main)
te = val(main, na_item='TE', time=an); tr = val(main, na_item='TR', time=an); b9 = val(main, na_item='B9', time=an)
pib = val(gdp, time=an); pop_an = max(c['time'] for c, v in pop); habitants = val(pop, time=pop_an)
fonc = ['Services publics généraux (dont charge de la dette)', 'Défense', 'Ordre et sécurité publics', 'Affaires économiques', "Protection de l'environnement",
        'Logement et équipements collectifs', 'Santé', 'Loisirs, culture et culte', 'Enseignement', 'Protection sociale']
an_f = max(c['time'] for c, v in cof if c['cofog99'] == 'TOTAL'); tot_f = val(cof, cofog99='TOTAL', time=an_f)
cout = {
 'sources': {'eurostat': 'https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table', 'cofog': 'https://ec.europa.eu/eurostat/databrowser/view/gov_10a_exp/default/table',
             'pib': 'https://ec.europa.eu/eurostat/databrowser/view/nama_10_gdp/default/table', 'population': 'https://ec.europa.eu/eurostat/databrowser/view/demo_pjan/default/table',
             'collecte': AUJ, 'maj': {'gov_10a_main': upd1, 'nama_10_gdp': upd2, 'demo_pjan': upd3, 'gov_10a_exp': upd4}},
 'annee': an, 'depenses_meur': te, 'recettes_meur': tr, 'solde_meur': b9, 'pib_meur': pib, 'population': habitants, 'annee_population': pop_an,
 'part_pib': round(te / pib * 100, 1), 'par_habitant_eur': round(te * 1e6 / habitants), 'par_jour_eur': round(te * 1e6 / habitants / 365, 1),
 'annee_fonctions': an_f, 'total_fonctions_meur': tot_f,
 'fonctions': [{'code': 'GF%02d' % i, 'nom': fonc[i - 1], 'meur': val(cof, cofog99='GF%02d' % i, time=an_f)} for i in range(1, 11)],
 'comparaison_pib': sorted([{'geo': c['geo'], 'part': v, 'annee': c['time']} for c, v in cmp_ if c['na_item'] == 'TE' and v is not None], key=lambda x: -x['part']),
}
(R/'data/cout.json').write_text(json.dumps(cout, ensure_ascii=False, indent=1), encoding='utf8')
print('presse:', presse['par_annee'][-1], '| cout:', an, round(te), cout['part_pib'], cout['par_habitant_eur'], cout['par_jour_eur'])
