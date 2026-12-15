<!-- socle: couche=backlog zone=publique -->
# T-0297 — L'étape renommer de la garde demande list_sessions avec limit 10

> statut : fait · origine : J-2026-12-15-O · besoin : B-0449 · lu : backlog@24495af8 · ref : D-0296@eed21f34, ce commit

Un commit. Dans `engine/socle/templates/handoff-steps.md` et son
pendant anglais, l'étape `renommer` dit `limit` 10 au lieu de 100 ; le
test de l'étape (`tests/test_passation.py`,
`test_le_depot_a_son_adresse_la_reprise_passe_a_coche_ses_sessions_terminees`)
suit, sous D-0296 si `tests.attendus` le demande. La note de version
`2026-12-15-d` n'est pas encore chez les pilotes : elle se complète
plutôt qu'une note nouvelle, si le moteur l'accepte ; sinon une note
nouvelle, et les deux prompts de mise à jour.

## Fait quand

- [x] Un test lit, dans l'étape `renommer` imprimée en français et en anglais, `list_sessions` avec `mine` et `limit` 10
