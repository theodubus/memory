<!-- socle: couche=backlog zone=publique -->
# B-0396 — La suite du socle tourne en CI aussi sous Python 3.11 et 3.14, en parallèle, sans allonger l'attente

> statut : fait · origine : J-2026-11-29-E · ref : D-0252, ADR-0001, J-2026-10-22-G, J-2026-11-28-M, ce commit · lu : backlog@bf477fe2

Le point 3 de la revue de cap 13 (J-2026-11-29-A), retenu par Théo
(D-0252) : « ok si c'est faisable en parallèle et que l'attente totale ne
change pas ». La CI fixe Python 3.12 ; 3.11 est le plancher d'ADR-0001,
3.14 le Python de la machine de Théo. Deux défauts propres à 3.14 sont
passés ainsi (J-2026-10-22-G, J-2026-11-28-M).

La CI de ce dépôt est posée par l'installeur depuis le gabarit
`engine/socle/templates/socle.yml`, et protégée : la conception dira si
la matrice va dans le gabarit, donc dans la CI de chaque projet, ou dans
celle de l'atelier seule, et ce que Théo a à approuver.

## Satisfait quand

- [x] la suite du socle tourne en CI sous Python 3.11, 3.12 et 3.14, en parallèle
- [x] l'attente d'une CI complète ne s'allonge pas de plus que l'écart entre ses versions
