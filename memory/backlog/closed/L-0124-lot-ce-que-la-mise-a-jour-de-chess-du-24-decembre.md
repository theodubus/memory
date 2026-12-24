<!-- socle: couche=backlog zone=publique -->
# L-0124 — Lot — ce que la mise à jour de chess du 24 décembre a montré : l'action de l'humain rendue trop tôt, l'audit qui noie les étapes

> statut : fait · origine : J-2026-12-24-J · après : T-0395, T-0396 · lu : backlog@b0141062 · utilisation-début : 41 % @ 2026-12-24T14:10:00Z, 31 % @ 2026-12-28T02:00:00Z · ref : ce commit · utilisation-fin : 52 % @ 2026-12-24T14:10:00Z, 32 % @ 2026-12-28T02:00:00Z

Deux défauts que chess a relevés en se mettant à jour : ce que l'état donne à Théo sans qu'il puisse le faire, et une sortie de
l'installeur où ses étapes se perdent. Ils touchent ce que l'agent lit avant d'écrire son récap ou de suivre la marche, dans
`engine/socle/`, et partent dans la version d'après la 0.3.3.

## Revues

### Passe 1 — 2026-12-24

Commits : 0e2561fb..45121ef2
- Bloquant : le regroupement de `check --short` contredisait la lettre d'ADR-0077, sans l'amender
- Ouvre : rien
