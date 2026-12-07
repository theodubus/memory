<!-- socle: couche=backlog zone=publique -->
# B-0423 — Sous Maintenant, la feuille de route ne dit pas le besoin d'une tâche prête, ni les autres tâches prêtes de ce besoin ; l'état non plus

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : ce commit

Le retour 10 de chess (J-2026-12-05-A), relevé par l'humain le
4 décembre. Sous « Maintenant », une tâche prête s'affiche par son seul
titre (`rendu`, `engine/socle/roadmap.py`), sans la ligne « besoin : »
que porte un lot en cours, et une seule s'affiche ; `socle state` dit
« tâche prête : T-NNNN — titre ». Chez chess, une tâche du sondage des
tables de finale sans son besoin, en réserve, que rien d'autre ne
nommait, quand une autre tâche du même besoin était prête aussi : l'humain voit une tâche sans savoir à quoi
elle sert.

## Satisfait quand

- [x] Sous « Maintenant », une tâche prête dit son besoin et le nombre des autres tâches prêtes de ce besoin
- [x] L'état dit le besoin de chaque tâche prête qu'il nomme
