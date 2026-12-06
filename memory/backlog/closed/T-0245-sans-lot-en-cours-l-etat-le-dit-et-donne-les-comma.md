<!-- socle: couche=backlog zone=publique -->
# T-0245 — Sans lot en cours, l'état le dit et donne les commandes qui en forment et en démarrent un

> statut : fait · origine : J-2026-11-29-AF · besoin : B-0403 · lu : backlog@4c9c2114 · ref : ce commit

Une ligne de `socle state`, sous le backlog, quand aucun lot n'est en
cours : « lot : aucun en cours », avec `socle new batch` et `socle start
L-NNNN --usage …`. Avec sa note de version, française et anglaise.

## Fait quand

- [x] un test voit la ligne dans l'état d'un projet sans lot en cours, et ne la voit pas quand un lot est en cours
