<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0093, la revue de cap générique dans le produit (B-0466, D-0323) :
T-0325 (26521cc4) et T-0326 (fbba38b5) commitées ; la revue
adversariale faite, son bloquant corrigé (0107bfc9, J-2026-12-21-A).
Rien n'est encore poussé : trois valeurs attendues de
`tests/test_skills.py` (la liste des skills du produit, la ligne de
l'installeur, leur nombre, 7 → 8) attendent la réponse de Théo, posée
dans la conversation ; d'ici là, ces trois tests échouent.

## Prochaines étapes

1. La réponse de Théo consignée en séance, puis les trois valeurs
   changées et `verify --fast`.
2. Le push, la pull request, la clôture de L-0093, la fusion sur la CI
   verte, la distribution, `socle prune-branches`.
3. Le lot suivant : T-0327, sa spécification, puis sa question à Théo
   avant le code.
