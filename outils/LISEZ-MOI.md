# Outils du site

- `generer.py` : génère `index.html`, `medias/`, `argent/` depuis `data/argent.json` et réinjecte la marque dans `taille/` (page écrite à la main). Lancer : `python3 outils/generer.py`.
- `marque.py` : marque (icône, titre, « Proposé par L’humain », réseaux), menu à onglets, thèmes clair « Papier » / sombre « Encre », écran d’intro.
- `tableau.py` : **modèle de tableau réutilisable**. Voir la docstring en tête du fichier. Un seul appel `tableau.tableau(colonnes, lignes)` donne un vrai tableau sur ordinateur et des cartes sur mobile, aux couleurs du thème. Ne pas écrire de `<table>` à la main : passer par ce module.
