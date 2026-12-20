<!-- socle: couche=decisions zone=publique -->
# ADR-0153 — Le bloc de code de la feuille de route, marqué diff, ne passe pas à la ligne ; les besoins d'un jalon à 3 espaces, le terminal à 48

> statut : acceptée · date : 2026-12-20 · validation : D-0329@e0c506dc · source : B-0477@9dbc97b2, T-0324@e67c8000, D-0330@1f4f115d, ADR-0151@ca898639, ADR-0152@683988e3, ADR-0125@3e50944c, C-0019@d9242bea · lu : decisions@65bc2b7f

## Contexte

ADR-0151@ca898639 faisait couper le bloc de code de la feuille de route à
34 caractères, la suite sous sa colonne, en croyant que l'application du
téléphone de Théo ne le ferait jamais défiler. L'essai de B-0477@9dbc97b2
l'a démenti : sur son téléphone, un bloc marqué `text`, ou sans langage,
passe à la ligne vers 34 caractères, malgré son réglage ; un bloc marqué
`diff` défile. Théo a choisi le bloc marqué `diff`, sans coupure, les
besoins d'un jalon à 3 espaces, le terminal à 48 (D-0329@e0c506dc), puis
validé les dix valeurs attendues qui changent (D-0330@1f4f115d).

## Décision

`markdown` ouvre le bloc par une clôture marquée `diff` et y met le texte
du terminal sans coupure (`texte`, `largeur=None`) : chaque entrée sur sa
ligne, avec les mêmes mots qu'au terminal ; les besoins d'un jalon y
viennent à `RETRAIT_BLOC`, 3 espaces, sous le crochet de son compte. La
constante `BLOC` disparaît. Aucune ligne de la sortie ne commence par
une marque qu'un rendu `diff` colore (`+`, `-`, `@`, `!`). Le terminal
garde `LARGEUR`, 48, ses besoins sous le titre du jalon, et les marques
▶ et ✓ y comptent pour deux (ADR-0152@683988e3). La fin de tour
reconnaît la sortie collée coupée à 48, ou sans coupure aux besoins à 3
espaces (ADR-0125@3e50944c) ; plus celle coupée à 34 (C-0019@d9242bea).

## Conséquences

Sur le téléphone de Théo, la feuille de route défile, chaque entrée sur
sa ligne, comme au terminal ; un titre long ne prend plus plusieurs
lignes. Le résumé de la CI porte le même bloc. Une autre application,
qui ne ferait pas défiler un bloc `diff`, le passerait à la ligne en
colonne 0 : la coupure se rétablirait alors par une largeur rendue à
`markdown`. Se défait en rendant à `markdown` la clôture `text` et une
largeur, et aux dix tests de D-0330 leur valeur d'avant.
