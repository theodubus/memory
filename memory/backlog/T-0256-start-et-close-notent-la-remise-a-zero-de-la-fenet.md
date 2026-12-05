<!-- socle: couche=backlog zone=publique -->
# T-0256 — start et close notent la remise à zéro de la fenêtre ; un coût à cheval sur deux fenêtres se dit inconnu

> statut : ouvert · origine : J-2026-12-05-A · besoin : B-0417 · lu : backlog@c68c35ac

`socle start` et `socle close --usage` acceptent la remise à zéro de
chaque fenêtre (`<utilisation>@<remise>`, comme `handoff write`) et la
notent ; un coût à cheval sur deux fenêtres se dit inconnu et n'entre pas
dans l'estimation. `FORMAT.md` et le skill `socle-batch` le disent.

## Fait quand

- [ ] Un test de la clôture et un de l'estimation : deux remises différentes donnent un coût inconnu
