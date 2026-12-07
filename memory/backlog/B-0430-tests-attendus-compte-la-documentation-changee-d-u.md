<!-- socle: couche=backlog zone=publique -->
# B-0430 — tests.attendus compte la documentation changée d'un test parmi ses valeurs attendues, et avertit qu'elle exige une validation humaine

> statut : ouvert · origine : J-2026-12-07-AG · lu : backlog@e6ef5532

Vu à la revue de L-0074 (J-2026-12-07-AG) : `lits()`
(`engine/socle/checks_tests.py`) compte la documentation qui ouvre le
corps d'un test parmi ses littéraux ; une documentation changée fait
avertir « valeurs changées hors des assertions … exige une validation
humaine » (politique, point 2), en mode projet comme en mode amont, où
elle empêche aussi l'exemption d'ADR-0110 et d'ADR-0136 de taire
l'avertissement. Une documentation n'est pas une valeur attendue ;
l'avertissement pousse l'agent à une demande inutile.

## Satisfait quand

- [ ] Un test dont seule la documentation change ne fait pas avertir `tests.attendus`
