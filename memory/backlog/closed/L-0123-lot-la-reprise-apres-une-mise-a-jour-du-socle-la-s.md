<!-- socle: couche=backlog zone=publique -->
# L-0123 — Lot — la reprise après une mise à jour du socle, la session qui enfle, la CI jouée deux fois

> statut : fait · origine : J-2026-12-24-D · après : T-0392, T-0393, T-0394, T-0391 · lu : backlog@ffac9497 · utilisation-début : 6 % @ 2026-12-24T14:10:00Z, 26 % @ 2026-12-28T02:00:00Z · ref : ce commit · utilisation-fin : 72 % @ 2026-12-24T14:10:00Z, 35 % @ 2026-12-28T02:00:00Z

Ce que la mise à jour de turtle_survival a montré, et que la version d'après la 0.3.3 doit porter : trois gênes qui coûtent à
chaque lot d'un projet, une reprise refusée, des jetons, des minutes de CI. Elles touchent les mêmes gabarits : les étapes de la
reprise, les skills `socle-batch` et `socle-update`, le workflow. Une seule relance de l'installeur remet leurs copies d'ici.

T-0391 vient en dernier : elle change la valeur attendue d'un test, et attend la réponse de Théo. T-0392 change une garde :
revue adversariale.

## Revues

### Passe 1 — 2026-12-24

Commits : 111481a0..b3b5c14c
- Bloquant : une suite de la session d'avant, rebasée avec sa passation, acceptée
- Ouvre : rien

### Passe 2 — 2026-12-24

Commits : 8a4cbd5f..9dfa115f
- Bloquant : origine muette, un `main` qui n'est pas la branche par défaut écrit dans le workflow
- Bloquant : la note de version, qui promettait alors chaque push jugé
- Ouvre : rien
