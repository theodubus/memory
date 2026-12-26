<!-- socle: couche=backlog zone=publique -->
# T-0416 — Le hook accepte pour la fusion tout commit que ce clone a poussé, pas seulement la tête locale

> statut : fait · origine : J-2026-12-26-A · besoin : B-0545 · après : D-0386 · lu : backlog@c6045062 · ref : J-2026-12-26-E

Un commit : `fusion_par_l_api` (`engine/socle/hooks.py`) compare `sha` aux commits de `_lire_pousses`, son message le dit, sans changer
aucune valeur attendue ; une note de version dans les deux langues, ADR-0126 amendée.

## Fait quand

- [x] Un test fusionne la tête poussée avec un commit local d'avance, là où le commit d'avant la refuse
- [x] Les refus d'ADR-0126 tiennent, ses tests inchangés
