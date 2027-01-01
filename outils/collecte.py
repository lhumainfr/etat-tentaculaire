#!/usr/bin/env python3
"""Télécharge les données publiques officielles et écrit data/presse.json et data/cout.json (valeurs recalculées à la source).
Sources : ministère de la Culture (data.gouv.fr) pour les aides à la presse ; Eurostat pour le coût des administrations publiques.
Usage : python3 outils/collecte.py   (réseau requis). Chaque fichier garde l'URL, la date de collecte et la date de mise à jour de la source."""
import csv, io, json, re, zipfile, collections, datetime, urllib.request, pathlib
import xml.etree.ElementTree as ET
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
# Fonctions (COFOG) : tableau 3.301 de l'Insee, qui paraît en décembre, avant Eurostat. Même total et même année que les dépenses ci-dessus.
PAGE_COFOG = 'https://www.insee.fr/fr/statistiques/8988847'; XLSX_COFOG = 'https://www.insee.fr/fr/statistiques/fichier/8988847/T_3301_fr.xlsx'
def feuille(data, i=0):
    N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; z = zipfile.ZipFile(io.BytesIO(data))
    ss = [''.join(t.text or '' for t in x.iter(N + 't')) for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    fs = sorted((n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml', n)), key=lambda n: int(re.findall(r'\d+', n)[0]))
    for l in ET.fromstring(z.read(fs[i])).iter(N + 'row'):
        d = {}
        for c in l.iter(N + 'c'):
            v = c.find(N + 'v')
            if v is not None: d[re.match('[A-Z]+', c.get('r'))[0]] = ss[int(v.text)] if c.get('t') == 's' else v.text
        yield d
T = [l for l in feuille(get(XLSX_COFOG))]
annees = next(l for l in T if '1995' in l.values()); col, an_f = max(((k, v) for k, v in annees.items() if re.fullmatch(r'\d{4}', str(v))), key=lambda x: x[1])
COF = {l['C']: round(float(l[col]) * 1000, 1) for l in T if l.get('A') == 'OTE'}
def val(lst, **kw):
    for c, v in lst:
        if all(c.get(k) == x for k, x in kw.items()): return v
an = max(c['time'] for c, v in main)
te = val(main, na_item='TE', time=an); tr = val(main, na_item='TR', time=an); b9 = val(main, na_item='B9', time=an)
pib = val(gdp, time=an); pop_an = max(c['time'] for c, v in pop); habitants = val(pop, time=pop_an)
fonc = ['Services publics généraux (dont charge de la dette)', 'Défense', 'Ordre et sécurité publics', 'Affaires économiques', "Protection de l'environnement",
        'Logement et équipements collectifs', 'Santé', 'Loisirs, culture et culte', 'Enseignement', 'Protection sociale']
tot_f = COF['_Z']
assert an_f == an and abs(tot_f - te) < 50, 'la ventilation par fonction et le total ne portent pas sur la même année'
cout = {
 'sources': {'eurostat': 'https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table', 'cofog': PAGE_COFOG,
             'pib': 'https://ec.europa.eu/eurostat/databrowser/view/nama_10_gdp/default/table', 'population': 'https://ec.europa.eu/eurostat/databrowser/view/demo_pjan/default/table',
             'collecte': AUJ, 'maj': {'gov_10a_main': upd1, 'nama_10_gdp': upd2, 'demo_pjan': upd3}},
 'annee': an, 'depenses_meur': te, 'recettes_meur': tr, 'solde_meur': b9, 'pib_meur': pib, 'population': habitants, 'annee_population': pop_an,
 'part_pib': round(te / pib * 100, 1), 'par_habitant_eur': round(te * 1e6 / habitants), 'par_jour_eur': round(te * 1e6 / habitants / 365, 1),
 'annee_fonctions': an_f, 'total_fonctions_meur': tot_f,
 'fonctions': [{'code': 'GF%02d' % i, 'nom': fonc[i - 1], 'meur': COF['GF%02d' % i]} for i in range(1, 11)],
}
(R/'data/cout.json').write_text(json.dumps(cout, ensure_ascii=False, indent=1), encoding='utf8')
print('presse:', presse['par_annee'][-1], '| cout:', an, round(te), cout['part_pib'], cout['par_habitant_eur'], cout['par_jour_eur'])

# ---------- Subventions : opérateurs de l'État (PLF 2027, subventions LFI 2026 et PLF 2027) et associations (jaune PLF 2025) ----------
ODS = 'https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/'
def ods_meta(ds): return json.loads(get(ODS + ds))['metas']['default']
def ods_records(ds, **params):
    from urllib.parse import urlencode
    return json.loads(get(ODS + ds + '/records?' + urlencode(params)))['results']
DS_OP = 'plf-2027-pap-operateurs-subventions-lfi-n-1-et-plf-n'
ops = json.loads(get(ODS + DS_OP + '/exports/json'))
def tot_op(r, p): return sum((r.get(f'{p}_cp_{k}') or 0) for k in ('scsp_32', 'dot_fonds_propre_72', 'subv_inv_53', 'transferts_t6'))
agg = collections.defaultdict(lambda: [0.0, 0.0])
for r in ops:
    agg[r['operateur'].strip()][0] += tot_op(r, 'lfi_n_1'); agg[r['operateur'].strip()][1] += tot_op(r, 'plf_n')
op_tot26 = sum(v[0] for v in agg.values()); op_tot27 = sum(v[1] for v in agg.values())
operateurs = {
 'source': {'titre': 'PLF 2027, PAP Opérateurs : subventions LFI N-1 et PLF N (ministères économiques et financiers)', 'url': 'https://data.economie.gouv.fr/explore/dataset/' + DS_OP + '/',
            'maj': ods_meta(DS_OP)['modified'], 'collecte': AUJ, 'licence': 'Licence Ouverte v2.0 (Etalab)'},
 'perimetre': 'crédits de paiement de l’État aux opérateurs : subvention pour charges de service public, dotations en fonds propres, subventions d’investissement et transferts',
 'nb_operateurs': len(agg), 'total_lfi_2026': round(op_tot26), 'total_plf_2027': round(op_tot27),
 'top': [{'operateur': k, 'lfi_2026': round(v[0]), 'plf_2027': round(v[1])} for k, v in sorted(agg.items(), key=lambda x: -x[1][0])[:15]],
}
DS_AS = 'plf25-donnees-de-l-annexe-jaune-effort-financier-de-l-etat-en-faveur-des-associations'
DS_PROG = 'plf25-depenses-2025-du-bg-et-des-ba-selon-nomenclatures-destination-et-nature'
progs = {str(int(float(r['programme']))): r['libelle_programme'] for r in ods_records(DS_PROG, select='programme,libelle_programme', group_by='programme,libelle_programme', limit=300) if r.get('programme') is not None}
tot_as = ods_records(DS_AS, select='sum(montant) as total, count(*) as n', limit=1)[0]
par_prog = ods_records(DS_AS, select='programme, sum(montant) as total, count(*) as n', group_by='programme', order_by='total desc', limit=12)
par_siren = ods_records(DS_AS, select='siren, sum(montant) as total, count(*) as n', group_by='siren', order_by='total desc', limit=15)
benef = []
for r in par_siren:
    if not r['siren'] or r['siren'].startswith('NR'): continue
    d = ods_records(DS_AS, select='denomination, programme, sum(montant) as t', where=f"siren='{r['siren']}'", group_by='denomination,programme', order_by='t desc', limit=1)[0]
    benef.append({'siren': r['siren'], 'nom': d['denomination'].replace('\xa0', ' ').strip(), 'programme': str(d['programme']), 'libelle_programme': progs.get(str(d['programme']), ''), 'euros': round(r['total']), 'lignes': r['n']})
associations = {
 'source': {'titre': 'PLF 2025, annexe jaune « Effort financier de l’État en faveur des associations » (ministères économiques et financiers)', 'url': 'https://data.economie.gouv.fr/explore/dataset/' + DS_AS + '/',
            'maj': ods_meta(DS_AS)['modified'], 'collecte': AUJ, 'licence': 'Licence Ouverte v2.0 (Etalab)', 'programmes_libelles': 'PLF 2025, dépenses du budget général selon destination et nature'},
 'total': round(tot_as['total']), 'lignes': tot_as['n'],
 'par_programme': [{'programme': str(r['programme']), 'libelle': progs.get(str(r['programme']), ''), 'euros': round(r['total']), 'lignes': r['n']} for r in par_prog],
 'top_beneficiaires': benef[:10],
}
(R/'data/subventions.json').write_text(json.dumps({'operateurs': operateurs, 'associations': associations}, ensure_ascii=False, indent=1), encoding='utf8')
print('subventions: opérateurs', operateurs['nb_operateurs'], round(op_tot26/1e9, 1), '| associations', round(tot_as['total']/1e9, 2), tot_as['n'])

# ---------- Coût : détail par nature, sous-secteur, sous-fonction, séries (Eurostat) ----------
CO = json.loads((R/'data/cout.json').read_text(encoding='utf8'))
AN = CO['annee']
_, nat = eurostat('gov_10a_main', 'unit=MIO_EUR&sector=S13&geo=FR&time=' + AN)
N = {c['na_item']: v for c, v in nat}
te = N['TE']
parts = [('prestations', N['D62_D632PAY']), ('remuneration', N['D1PAY']), ('achats', N['P2']), ('investissement', N['P5']),
         ('interets', N['D4PAY']), ('subventions', N['D3PAY']), ('autres_transferts', N['D7PAY'])]
reste = te - sum(v for _, v in parts)
CO['nature'] = {'annee': AN, 'total_meur': te, 'lignes': [{'cle': k, 'meur': v} for k, v in parts] + [{'cle': 'autres', 'meur': round(reste, 1)}],
                'source': 'https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table?lang=en'}
_, sec = eurostat('gov_10a_main', 'unit=MIO_EUR&na_item=TE&geo=FR&time=%s&sector=S1311&sector=S1313&sector=S1314' % AN)
CO['secteurs'] = {'annee': AN, 'lignes': [{'cle': c['sector'], 'meur': v} for c, v in sec]}
_, ser = eurostat('gov_10a_main', 'unit=PC_GDP&sector=S13&na_item=TE&geo=FR&sinceTimePeriod=1995')
CO['serie_depenses_pib'] = [{'annee': c['time'], 'part': v} for c, v in sorted(ser, key=lambda x: x[0]['time'])]
_, det = eurostat('gov_10dd_edpt1', 'unit=PC_GDP&sector=S13&na_item=GD&geo=FR&sinceTimePeriod=2015')
CO['dette_pib'] = [{'annee': c['time'], 'part': v} for c, v in sorted(det, key=lambda x: x[0]['time'])]
sf2 = sorted([(k, v) for k, v in COF.items() if len(k) == 6], key=lambda x: -x[1])
CO['sous_fonctions'] = {'annee': AN, 'lignes': [{'code': k, 'meur': v} for k, v in sf2[:20]]}
(R/'data/cout.json').write_text(json.dumps(CO, ensure_ascii=False, indent=1), encoding='utf8')
print('détail du coût ajouté')
