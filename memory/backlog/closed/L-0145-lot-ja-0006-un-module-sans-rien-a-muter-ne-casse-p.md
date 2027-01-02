<!-- socle: couche=backlog zone=publique -->
# L-0145 — Lot JA-0006 — un module sans rien à muter ne casse plus le balayage, et la 0.8.1

> statut : fait · origine : J-2027-01-02-A · après : T-0446 · lu : backlog@bde3a3b9 · utilisation-début : 1 % @ 2027-01-02T12:10:00Z, 93 % @ 2027-01-03T20:00:00Z · ref : ce commit · utilisation-fin : 12 % @ 2027-01-02T12:10:00Z, 94 % @ 2027-01-03T20:00:00Z

Une seule tâche, le seul retour connu des projets : elle touche `engine/socle/mutation.py`, et sort la 0.8.1 (D-0395@041f01a0). Le verdict casse moins qu'avant : un garde-fou change, sa revue est adversariale
(`socle-review`). La description de la pull request dit `Closes #258`.

## Revues

### Passe 1 — 2027-01-02

Commits : 6a47b722..163e1ef3

- Bloquant : une exclusion lue autrement que Stryker, sa casse d'abord, met au vert un module qu'il n'a pas lu
- Bloquant : un motif comme `[user-id]` fait planter tout le verdict
- Ouvre : rien
