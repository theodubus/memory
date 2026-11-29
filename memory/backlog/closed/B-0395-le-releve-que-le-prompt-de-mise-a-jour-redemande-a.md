<!-- socle: couche=backlog zone=publique -->
# B-0395 — Le relevé que le prompt de mise à jour redemande à chess se juge critère par critère, et se mesure par socle consumption

> statut : fait · origine : J-2026-11-29-E · ref : D-0250, D-0251, D-0249, B-0394, D-0253, ce commit · lu : backlog@bf477fe2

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

Le 29 novembre, le point 1 de la revue de cap 14 (D-0253,
J-2026-11-29-T) : `socle consumption` ne voit ni les réveils ni les
skills, que comptait la valeur d'avant, et compte les requêtes au
modèle plutôt que les appels d'outil ; le prompt dit, pour chaque
nature d'appel, qui la compte, pour que le critère 5 se juge sur la
même base des deux côtés.

## Satisfait quand

- [x] le prompt de mise à jour de chess demande, pour chacun des cinq critères de l'état satisfaisant, la mesure qui le juge, sa valeur d'avant et son verdict
- [x] le prompt ne demande de constat que rattaché au critère qu'il contredit, les autres à la réserve
- [x] le prompt fait mesurer les appels du socle et les refus de la séance par socle consumption
- [x] le prompt dit, pour chaque nature d'appel qui faisait les 37 % du 28 novembre (contrôles et rangement, appels autour d'un commit ou d'un push, réveils, skills chargés), qui la compte, socle consumption ou chess à la main, et fait lancer la commande aussi sur la séance du 28 si sa transcription existe encore (D-0253)
