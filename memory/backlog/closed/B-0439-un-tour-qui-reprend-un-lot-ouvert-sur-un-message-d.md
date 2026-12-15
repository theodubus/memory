<!-- socle: couche=backlog zone=publique -->
# B-0439 — Un tour qui reprend un lot ouvert sur un message de l'humain ne se demande pas si changer de session paie, et rien ne dit la taille du contexte

> statut : fait · origine : J-2026-12-14-A · lu : backlog@929a2f7e · ref : ce commit

Le retour 6 de turtle_survival du 14 décembre (J-2026-12-14-A) : le
12 décembre, l'humain a envoyé un nouveau tour de retours à une session
dont le contexte dépassait 395 000 jetons ; l'agent l'a traité sur
place, une centaine d'appels de plus. L'humain : « Le socle ne dit pas
de changer de session dans ces cas là ? ». Le produit (C − B) × N y
aurait donné quelque 30 millions de jetons, six fois le seuil.

Vérifié : dans `socle-batch` (« La consommation »), le critère ne se
pose qu'à la fin d'un lot. Un lot ouvert qui attend les retours de
l'humain n'a pas de fin entre deux tours : rien ne fait faire le calcul.
Ni l'état ni la fin de tour ne disent la taille du contexte, que la
transcription donne (`engine/socle/consumption.py` la lit déjà).

## Modèle de menace

Le refus arrête un agent qui commencerait un tour de travail de plus
dans une session dont le contexte le rend plus coûteux qu'une session
neuve, sans le savoir ni le dire (ADR-0140). Il laisse passer tout tour
en deçà du seuil, et ne refuse qu'une fois par session : ensuite,
l'humain seul le lit, à chaque tour, et décide. Une transcription
illisible ne dit rien : le refus ne doit jamais bloquer la fin de tour
pour une lecture ratée.

## Satisfait quand

- [x] Le skill dit le critère au début de chaque tour qui reprend un lot ouvert sur un message de l'humain, comme à la fin d'un lot
- [x] Quand le contexte de la session rend un tour de travail plus coûteux qu'une session neuve, la fin de tour le dit, avec la taille du contexte, à l'humain comme à l'agent
