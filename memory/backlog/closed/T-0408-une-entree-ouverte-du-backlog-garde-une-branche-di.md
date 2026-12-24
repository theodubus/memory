<!-- socle: couche=backlog zone=publique -->
# T-0408 — Une entrée ouverte du backlog garde une branche distante (`branche : <nom>`), et l'état la dit à part, jamais à l'humain

> statut : fait · origine : J-2026-12-24-AG · besoin : B-0538 · ref : ce commit · lu : backlog@cd241e76

Un commit, selon la spécification de B-0538 : la lecture du champ, les listes de `engine/socle/human.py` et
`engine/socle/branches.py`, la ligne de l'état, `engine/socle/FORMAT.md`, le guide, une note de version dans les deux langues.

## Fait quand

- [x] Une branche inactive, puis une contenue dans la branche par défaut, nommées par une entrée ouverte : ni l'une ni l'autre dans `a_faire`, ni supprimées par `prune-branches` ; elles l'étaient avant
- [x] L'entrée close, les deux y reviennent ; un nom proche ou un motif ne garde rien
- [x] L'état dit la branche gardée et son entrée, dans les deux langues, et dit à l'agent comment garder une branche inactive
