<!-- socle: couche=backlog zone=publique -->
# T-0399 — Une clé de l'adaptateur dit sur quelle machine tournent les workflows du socle

> statut : ouvert · origine : J-2026-12-24-S · besoin : B-0531 · lu : backlog@83221dcb

La clé `ci_runner` de l'adaptateur, à côté de `ci_setup` (ADR-0191), dans les quatre gabarits, et sa place dans la
spécification des adaptateurs.

## Fait quand

- [ ] `ci_runner` change la machine des quatre workflows, dans les deux langues ; la copie publique la lit au commit qui part
- [ ] Sans elle, chaque workflow est celui d'avant, à l'octet
- [ ] Avec plusieurs adaptateurs, la première déclarée l'emporte, celle du principal d'abord
