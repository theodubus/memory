<!-- socle: couche=backlog zone=publique -->
# T-0373 — Deux sessions ne prennent plus le même numéro privé

> statut : fait · origine : J-2026-12-23-N · besoin : B-0515 · lu : backlog@30630287 · ref : ce commit

La spécification de B-0515, point 2. `pris_ailleurs`, `collisions` et `renumeroter`
(`engine/socle/identifiers.py`), et la règle des branches dans le skill
`socle-private-memory`.

## Fait quand

- [x] Un test : `socle new` passe le numéro privé qu'une branche du dépôt privé a déjà pris
- [x] Un défaut injecté : le même numéro privé pris de deux côtés est refusé avant la fusion ; son témoin sain passe
- [x] Un test : `socle renumber` répare une entrée privée, et refuse une demande privée déjà répondue
