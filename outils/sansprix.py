"""Retire les montants des intitulés de l'organigramme : tout ce qui est prix vit dans l'onglet Coût."""
import re
# remplacements précis quand la simple coupe de phrase donnerait un texte bancal
FIX = {
 ('Audiovisuel public', '3,86 milliards d’euros votés pour 2026'): 'Sociétés et organismes publics de télévision et de radio',
 ('Ressources propres du groupement', '10,9 M€ en 2024'): '',
 ('The New Europe', '8,5 M€ de l’Union européenne, novembre 2026'): 'Financé par l’Union européenne',
 ('Services hongrois, polonais et grec', '3,1 M€ de l’Union européenne, novembre 2026'): 'Financés par l’Union européenne',
 ('Union européenne', 'Jusqu’à 3,14 M€ pour le projet retenu fin 2024'): 'Projet retenu fin 2024',
 ('The European Correspondent', '2,6 M€ accordés en novembre 2026'): 'Projet retenu en novembre 2026',
 ('Actions multimédias', '21,1 M€ prévus par la décision de financement 2026'): 'Décision de financement 2026',
 ('Appel paneuropéen 2026', '16,6 M€ pour quatre projets, dont 11,6 M€ à Euronews'): 'Quatre projets, dont un pour Euronews',
 ('Pulse Z', 'Jusqu’à 2,26 M€'): 'Projet retenu avec ENTR',
 ('Perspectives 2', 'Jusqu’à 1,76 M€'): 'Projet retenu avec ENTR',
 ('Chaînes parlementaires', '35,6 M€ en 2026, hors du contrôle de l’Arcom'): 'Hors du contrôle de l’Arcom',
}
def a_prix(s): return bool(re.search(r'€|milliard', s or ''))
def nettoie(nom, note):
    if not a_prix(note): return note
    if (nom, note) in FIX: return FIX[(nom, note)]
    ph = [p for p in re.split(r'(?<=[a-z0-9€%])\. ', note) if not a_prix(p)]
    return '. '.join(ph)
def arbre(n):
    """n = [nom, note, enfants?] ; renvoie une copie sans montants."""
    out = [n[0], nettoie(n[0], n[1] if len(n) > 1 else '')]
    if len(n) > 2: out.append([arbre(c) for c in n[2]])
    return out
