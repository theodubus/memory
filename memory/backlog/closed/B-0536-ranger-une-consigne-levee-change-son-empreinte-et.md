<!-- socle: couche=backlog zone=publique -->
# B-0536 — Ranger une consigne levée change son empreinte, et la décision qui la lève en la citant est refusée

> statut : fait · origine : J-2026-12-24-AC · lu : backlog@022c8b3d · ref : D-0381

Vu chez JustCook (issue 218, JustCook-B-0093). `socle archive` range une consigne levée au journal en baissant ses titres d'un
niveau : un dièse de plus, et l'empreinte change sans que le texte ait changé. La décision qui la lève l'a citée avec l'empreinte
que donnait `socle show`, comme la commande le demande ; `memoire.lectures` la refuse alors, et son titre est gelé par la
réponse. L'agent n'a d'issue qu'un titre sans l'identifiant.

## Satisfait quand

- [x] Une consigne levée, citée par la décision qui la lève, puis rangée au journal, passe les contrôles
- [x] Une empreinte inventée ou périmée reste refusée
