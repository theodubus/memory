<!-- socle: couche=backlog zone=publique -->
# B-0474 — Le plafond de la semaine fait attendre une session programmée jusqu'à la remise à zéro de la semaine : ce qui reste de la semaine se perd

> statut : fait · origine : J-2026-12-20-H · ref : D-0317@59a08607, D-0306, B-0460, D-0333 · lu : backlog@e779e3e5

Une session programmée ne part jamais sur une semaine au-delà de
`[handoff] week_ceiling`, 75 % par défaut : son heure recule à la remise
à zéro de la semaine. Le 20 décembre, la semaine à 78 %, remise à zéro à
21 h, heure de Paris, la session partait à 21 h 05 ; les 22 points qui
restaient se perdaient. Théo, mot pour mot : « Non c'est bon mets la
après la remise de 5h / On va pas mettre 22% de weekly limit a la
poubelle » (D-0317@59a08607). Le 16 décembre déjà, il avait fait partir
tout de suite une session que ce plafond renvoyait au 21 (D-0306).

Le plafond garde de la semaine pour autre chose ; il n'a de sens que si
ce qu'il garde peut servir avant la remise à zéro. La règle qui le
remplace n'est pas tranchée : sa question d'intention se pose à Théo.

L'intention est tranchée (D-0320, J-2026-12-20-N), Théo, mot pour mot :
« Garder 75% defaut produit mais passer à 85% l'atelier ». Le défaut du
produit ne change pas ; l'atelier règle son plafond à 85 % dans sa
politique, le geste de Théo (T-0319). D-0310 l'avait déjà fait partir
au-delà du plafond.

## Satisfait quand

- [x] Une session programmée ne recule pas jusqu'à la remise à zéro de la semaine quand ce qui reste de la semaine se perdrait
