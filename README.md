# Treebanks du grec ancien — état de l'art pour l'harmonisation

Revue de littérature préparatoire à un article sur l'harmonisation des treebanks du grec ancien (cible : Universal Dependencies). Trois niveaux d'annotation sont suivis : **lemmatisation**, **parties du discours / morphologie**, **syntaxe**.

## Contenu

- **Page web : <https://t-wagret.github.io/treebanks-grec-ancien/>** (`index.html`) — fiches par projet, tableaux de divergences (lemmatisation, POS, syntaxe), synthèse des efforts d'harmonisation, points à vérifier, bibliographie.
- `reports/Treebanks du grec ancien.md` — source Markdown de la page ; modifier ce fichier puis lancer `python3 build.py` (nécessite `pip install markdown`) pour régénérer `index.html`.
- `research_notes/Treebanks du grec ancien/` — notes de recherche détaillées par axe, avec références complètes et citations :
  - `lignee_agdt_perseus.md` — AGDT/Perseus, Gorman, Pedalion, Daphne, Harrington, GLAUx, OGA
  - `lignee_proiel.md` — PROIEL, Syntacticus
  - `papyrus_biblique_autres.md` — PapyGreek, PTNK, Nouveau Testament, byzantin, épigraphie
  - `lemmatisation_pos.md` — conventions de lemmes et jeux d'étiquettes
  - `treebanks_ud_grc.md` — treebanks UD du grec ancien
  - `efforts_harmonisation.md` — conversions, comparaisons, harmonisations

## Fiabilité

Chaque fait des notes porte un niveau de vérification : lu dans le texte intégral, lu par extraction automatique (citation à recontrôler mot à mot avant publication), ou non vérifié à la source. Les notes ont été produites par recherche documentaire assistée par IA (décembre 2026) : **toute citation doit être relue à la source avant d'entrer dans l'article.**
