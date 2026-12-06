<!-- socle: couche=backlog zone=publique -->
# B-0419 — La passation programmée recule son départ à la remise à zéro de la semaine au-delà de 75 %, sans réglage pour l'humain qui change lui-même de compte

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : J-2026-12-05-H

Le retour 4 de chess (J-2026-12-05-A), vu le 2 décembre : la garde
imprimait un départ cinq jours plus tard pour une suite de quelques
minutes. `PLAFONDS = (90.0, 75.0)` (`engine/socle/handoff.py`) recule le
départ à la remise à zéro de la semaine dès que son utilisation plus le
coût estimé passent 75 %, sans réglage ; l'humain de chess change
lui-même de compte quand le quota manque (une consigne de chess), comme
Théo dans l'atelier (C-0003@b3e65851). La politique se lit par
`Projet.pol`, sans schéma.

## Satisfait quand

- [x] Un projet règle dans sa politique le plafond de la semaine, jusqu'à ne pas en avoir, et la garde de la passation programmée le suit et le dit
