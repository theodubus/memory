<!-- socle: couche=backlog zone=publique -->
# L-0103 — Lot — le correctif Rust de chess que tests.regression refuse à tort

> statut : fait · origine : J-2026-12-21-AX · après : T-0341 · lu : backlog@73a2e636 · utilisation-début : 21 % @ 2026-12-22T01:10:00Z, 45 % @ 2026-12-27T20:00:00Z · ref : ce commit · utilisation-fin : 27 % @ 2026-12-22T01:10:00Z, 46 % @ 2026-12-27T20:00:00Z

Une tâche seule, urgente : B-0490 arrête deux pull requests de chess. Il
passe avant la fin de L-0102, et la mise à jour de chess le suit.

## Revues

### Passe 1 — 2026-12-21

Commits : 5b8290ca..134724cb
- Bloquant : un littéral effacé par des espaces, la ligne d'après lue comme la suite du bloc
- Bloquant : le second chevron de `<<` pas compté, le corps d'une fonction marquée perdu
- Bloquant : une virgule dans une chaîne de plusieurs lignes finit l'item
- Ouvre : rien
