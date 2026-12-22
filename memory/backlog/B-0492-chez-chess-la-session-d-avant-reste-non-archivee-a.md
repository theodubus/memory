<!-- socle: couche=backlog zone=publique -->
# B-0492 — Chez chess, la session d'avant reste non archivée à chaque reprise programmée

> statut : ouvert · origine : J-2026-12-22-A · pour : humain · ref : B-0441, B-0469, B-0480, C-0036@1dd1e2aa · lu : backlog@6a3dfe0a

Le retour de chess du 22 décembre
(`docs/fabrication/chess/mise-a-jour-2026-12-22.md`) : « la session d'avant
reste non archivée à chaque reprise programmée ». Théo a nommé cette gêne
lui-même, chez chess puis dans l'atelier (C-0036@1dd1e2aa) ; B-0441, B-0469
et B-0480 devaient la lever.

Ce qui est établi : dans l'atelier, chaque reprise programmée depuis le 21
décembre a archivé la session d'avant, par les mêmes étapes de la garde
(`engine/socle/templates/handoff-steps.md`), que chess avait depuis sa
mise à jour du 21 décembre. Ces étapes gardent une session qui travaille
encore, qui a du travail non poussé ou qu'une tâche programmée vise ; un
appel d'archivage peut aussi échouer. Laquelle de ces raisons joue chez
chess, son compte rendu ne le dit pas, et ses sessions ne se voient pas
depuis l'atelier.

## Le geste de Théo

Coller ce texte dans une session de chess, puis rapporter sa réponse dans
une session de memory :

```text
Pour l'atelier du socle : à la dernière reprise programmée, la session d'avant est restée non archivée. Donne-moi, sans rien corriger, les faits exacts, dans un bloc à copier :
1. ce que `get_session` rend aujourd'hui pour cette session d'avant : `session_status`, `status_bucket`, `unpushed_work`, `parent_session_id`, et son titre ;
2. les tâches programmées qui la visent (`list_triggers`), ou « aucune » ;
3. à cette reprise, as-tu appelé `archive_session` sur elle ? Si oui, sa réponse mot pour mot ; si non, la condition de l'étape de la garde qui t'en a empêché, et la valeur que tu avais lue.
```

## Satisfait quand

- [ ] La raison qui garde la session d'avant chez chess est établie sur ses propres faits
- [ ] Après une reprise programmée de chess, la session d'avant est archivée, ou le récap dit la raison, vraie, de la garder
