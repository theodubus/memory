<!-- socle: couche=backlog zone=publique -->
# B-0405 — L'état ne prévient pas qu'une couche bornée de la mémoire est presque pleine : le refus tombe sur l'entrée suivante

> statut : fait · origine : J-2026-11-29-AF · lu : backlog@4c9c2114 · ref : D-0338, ce commit

Hors critères dans le relevé d'après de chess du 29 novembre
(`docs/fabrication/chess/cout-et-frictions-2026-11-29.md`) : la mémoire
canonique de chess est à 19 996 octets sur 20 000, et le prochain fait
sera refusé. Vérifié dans `engine/socle/state.py` : l'état ne dit un
budget proche que pour le chantier actif (`alerte_budget_actif`). Le
refus de `memoire.budgets` tombera au commit du fait, et l'agent devra
alors resserrer la couche ou demander un budget plus grand, une
décision de l'humain.

Revu le 21 décembre par la revue de cap 22 (J-2026-12-21-P) : le
fichier des consignes de l'atelier est à 23 583 octets sur 24 000, et
deux des trois dernières consignes n'y tiendraient plus. Théo le sort de
la réserve et le place dans JA-0006 (D-0338).

## Satisfait quand

- [x] une couche bornée de la mémoire assez près de son budget pour refuser l'entrée suivante se lit dans l'état, avec sa voie, avant que le refus ne tombe
