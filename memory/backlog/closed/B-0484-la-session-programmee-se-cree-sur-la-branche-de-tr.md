<!-- socle: couche=backlog zone=publique -->
# B-0484 — La session programmée se crée sur la branche de travail, que la fusion par l'agent supprime ensuite : elle part sur une branche disparue

> statut : fait · origine : J-2026-12-21-X · lu : backlog@ec8caed0 · ref : ce commit

Vu en usage réel le 21 décembre (le constat 27 de chess,
`docs/fabrication/chess/mise-a-jour-2026-12-21.md`). Le skill
`socle-handoff` crée la session programmée avec pour `source_revision` la
branche de travail, « ou la branche par défaut quand la fusion l'a
supprimée » : il ne prévoit pas une fusion faite après la création. Chez
chess, la session de 20 h 05, programmée avant que la fusion attende la
réponse de Théo, pointait ensuite vers une branche disparue ; l'agent a dû
l'archiver, supprimer sa tâche et la recréer sur `main`. Non vu, la
session serait partie sur une branche absente, et la chaîne se serait
rompue sans que rien le dise. La garde place de toute façon la session
neuve sur la référence de la passation (« se placer sur origin/… »).

## Satisfait quand

- [x] Une session programmée part sur une référence qui existe encore à son départ, que la fusion par l'agent ait eu lieu avant ou après sa création
