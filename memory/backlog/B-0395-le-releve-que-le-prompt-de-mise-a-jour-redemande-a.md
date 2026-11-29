<!-- socle: couche=backlog zone=publique -->
# B-0395 — Le relevé que le prompt de mise à jour redemande à chess se juge critère par critère, et se mesure par socle consumption

> statut : ouvert · origine : J-2026-11-29-E · ref : D-0250, D-0251, D-0249, B-0394 · lu : backlog@bf477fe2

Les points 1 et 2 de la revue de cap 13 (J-2026-11-29-A), retenus par
Théo (D-0250, D-0251). Le relevé du 28 novembre ne demandait que trois
parties ; chess y a ajouté de lui-même 9 constats, dont 7 sont devenus
des besoins de JA-0006. Le prochain relevé, celui qui dira si l'état est
satisfaisant (D-0249), se juge sur les cinq critères, chacun par sa
mesure, sa valeur d'avant et un verdict ; un constat qui ne contredit
aucun critère va à la réserve sans retarder la pause. Ses appels du
socle se mesurent par `python3 .socle/socle consumption --session <id>`,
que chess a déjà (le choix le plus simple de D-0251 : sans code), base
de la liste appel par appel de B-0394.

## Satisfait quand

- [ ] le prompt de mise à jour de chess demande, pour chacun des cinq critères de l'état satisfaisant, la mesure qui le juge, sa valeur d'avant et son verdict
- [ ] le prompt ne demande de constat que rattaché au critère qu'il contredit, les autres à la réserve
- [ ] le prompt fait mesurer les appels du socle et les refus de la séance par socle consumption
