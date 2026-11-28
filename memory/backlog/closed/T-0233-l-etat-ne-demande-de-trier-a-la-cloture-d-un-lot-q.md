<!-- socle: couche=backlog zone=publique -->
# T-0233 — L'état ne demande de trier à la clôture d'un lot que les cinq besoins les plus anciens de la réserve

> statut : fait · origine : J-2026-11-28-G · besoin : B-0390 · ref : ADR-0118, D-0213, ce commit · lu : backlog@502e7c7c

Un commit. `memoire.a_placer` garde sa définition (le compte « à
placer » de la feuille de route, le tri entier qu'exige la clôture d'un
jalon) ; l'état n'en demande, à la clôture d'un lot, que les cinq plus
anciens : sans raison d'abord, puis par `trié` croissant, puis par
identifiant. Les autres attendent les lots suivants. Triés cinq par
cinq, leurs `trié` s'échelonnent : ils reviennent cinq par cinq.

## Fait quand

- [x] sur une réserve de trente besoins à placer, l'état n'en demande que cinq, les plus anciens, et dit combien attendent ; un test le montre
- [x] un tri réparti sur plusieurs lots ne fait pas revenir la réserve en un seul bloc, et un test le montre
