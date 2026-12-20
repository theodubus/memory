<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0093, la revue de cap générique dans le produit (B-0466, D-0323) :
T-0325 (26521cc4) et T-0326 (fbba38b5) commitées, pas encore poussées.
Trois valeurs attendues de `tests/test_skills.py` (la liste des skills
du produit, la ligne de l'installeur, leur nombre, 7 → 8) attendent la
réponse de Théo, posée dans la conversation : d'ici là, ces trois tests
échouent et le push attend.

## Prochaines étapes

1. La revue adversariale du lot (skill `socle-review`), par un relecteur
   sans contexte, après la remise à zéro des cinq heures.
2. La réponse de Théo consignée en séance, puis les trois valeurs
   changées, `verify --fast`, le push et la pull request.
3. La clôture de L-0093, la fusion sur la CI verte, la distribution.
4. Le lot suivant : T-0327, sa question à Théo avant le code.
