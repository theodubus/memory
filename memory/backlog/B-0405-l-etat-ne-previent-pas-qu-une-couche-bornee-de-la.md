<!-- socle: couche=backlog zone=publique -->
# B-0405 — L'état ne prévient pas qu'une couche bornée de la mémoire est presque pleine : le refus tombe sur l'entrée suivante

> statut : ouvert · origine : J-2026-11-29-AF · lu : backlog@4c9c2114 · réserve : hors critères du relevé d'après de chess du 29 novembre (D-0250) : vu une fois, le canonique de chess à 4 octets de son budget, sans refus encore · trié : L-0064

Hors critères dans le relevé d'après de chess du 29 novembre
(`docs/fabrication/chess/cout-et-frictions-2026-11-29.md`) : la mémoire
canonique de chess est à 19 996 octets sur 20 000, et le prochain fait
sera refusé. Vérifié dans `engine/socle/state.py` : l'état ne dit un
budget proche que pour le chantier actif (`alerte_budget_actif`). Le
refus de `memoire.budgets` tombera au commit du fait, et l'agent devra
alors resserrer la couche ou demander un budget plus grand, une
décision de l'humain.

## Satisfait quand

- [ ] une couche bornée de la mémoire assez près de son budget pour refuser l'entrée suivante se lit dans l'état, avec sa voie, avant que le refus ne tombe
