<!-- socle: couche=decisions zone=publique -->
# ADR-0135 — La revue de L-0073 corrige ADR-0134 : verify --fast juge la plage que le push enverra même quand la branche distante est la base de travail

> statut : acceptée · date : 2026-12-07 · source : ADR-0134@f692f1f1, B-0407@e0a4f54a, L-0073@e11b0197 · lu : decisions@35ed5d31

## Contexte

La revue adversariale de L-0073 a trouvé un bloquant dans la décision 2
d'ADR-0134 : la passe de la plage ne se lançait pas quand le commit de la
branche distante est la base de travail, « que la vérification juge
déjà ». La passe ordinaire de `verify --fast` tourne à l'étage git, qui
ne lance ni `docs.correspondance`, ni `tests.code-teste`, ni
`hooks.trace` ; le hook avant push les juge sur cette plage, à l'étage
de la CI. Le cas se produit quand la branche distante rejoint la pointe
de la branche par défaut : une fusion en avance rapide, une session qui
reprend une branche après sa fusion. Une fonction sans test, commitée,
passait `verify --fast` et se voyait refuser au push, ce que contredit
le premier critère de B-0407.

## Décision

La décision 2 d'ADR-0134 change : `verify --fast` juge la plage que le
push enverrait même quand le commit distant est la base de travail ; le
dédoublonnage retire ce que la passe ordinaire a déjà dit.
`push_de_la_branche` garde son paramètre `base`, que `cmd_verify` ne
donne plus. Le reste d'ADR-0134 tient.

## Conséquences

La passe coûte ses quelques secondes à chaque `verify --fast` d'une
branche poussée, même à la base. Un test le vérifie
(`tests/test_verify_plage.py`, une branche poussée à la base). Défaire :
redonner la base de travail à `push_de_la_branche` dans `cmd_verify`
(`engine/socle/cli.py`).
