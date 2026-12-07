<!-- socle: couche=backlog zone=publique -->
# B-0401 — socle new journal place l'entrée dans un fichier qui ne la tiendra pas remplie : le refus de budget vient après coup, et sa voie coûte trois appels

> statut : fait · origine : J-2026-11-29-AF · lu : backlog@4c9c2114 · ref : ce commit

Le constat 5 du relevé d'après de chess du 29 novembre, rattaché au
critère 3 de JA-0006, les refus
(`docs/fabrication/chess/cout-et-frictions-2026-11-29.md`). `socle new
journal` a placé une entrée dans le fichier du mois courant, à 6 Ko de
son budget de 80 000 octets ; remplie, l'entrée l'a porté à 80 056, et
`socle verify --fast` a refusé. Le refus était fondé, mais sa voie a
coûté trois appels : lire, situer, déplacer l'entrée vers le fichier
suivant, que la commande a ouvert juste après pour l'entrée d'après.

Vérifié dans `engine/socle/cli.py` : le fichier se choisit pour le
squelette plus 2 000 octets de marge (`memoire.fichier_journal`). Une
entrée qui rend compte d'une mise à jour ou d'un relevé en fait souvent
trois à six mille.

## Satisfait quand

- [x] une entrée remplie jusqu'à la taille d'une entrée longue ordinaire ne fait pas dépasser son budget au fichier que `socle new journal` lui a choisi
