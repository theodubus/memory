<!-- socle: couche=backlog zone=publique -->
# B-0496 — Le hook avant push juge le commit qui part avec les garde-fous non commités de l'arbre : une demande seule est refusée à tort

> statut : fait · origine : J-2026-12-22-P · ref : J-2026-12-22-M@f7e5ae45, ce commit · lu : backlog@54260f02

Vu chez JustCook le 22 décembre : pendant sa mise à jour, le push de la
demande seule a été refusé par `cliquet.garde-fous` et `memoire.budgets`,
pour des garde-fous modifiés dans l'arbre et pas encore commités, qui ne
partaient pas. Le hook dit juger « ce qui part : le dernier commit, et non
l'arbre », mais ne lit au commit que les fichiers jugés, pas les garde-fous
qui les jugent. Rejoué ici : un budget relevé dans l'arbre, sans commit,
fait refuser un commit sain ; l'arbre remis, le même commit passe. Dans
l'autre sens, un commit qui assouplit passe si l'arbre l'a déjà défait, et
seule la CI le refuse.

## Satisfait quand

- [x] un push se juge avec les garde-fous du commit qui part, quoi que l'arbre contienne
