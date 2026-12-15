<!-- socle: couche=backlog zone=publique -->
# T-0295 — La garde d'une reprise fait passer à ✅ les sessions terminées du même projet dont le nom dit encore ✋ ou ▶️

> statut : fait · origine : J-2026-12-15-A · besoin : B-0446 · lu : backlog@80ec7e23 · ref : D-0295@dc2b02c3, J-2026-12-15-K

Un commit. Où va la règle, et ses octets (D-0289) : aucun octet de
skill ni d'`AGENTS.md`. Le moment : la reprise, où la garde de la
passation imprime déjà ses étapes (`socle handoff check`), celle de la
chaîne comprise ; une session qui ne reprend pas de passation ne
renomme rien. La place : une étape `renommer`, après `chaine`, dans
`engine/socle/templates/handoff-steps.md` et son pendant anglais, son
dépôt rempli par le moteur (`sessions.depot`, le nom des sessions) dans
`engine/socle/handoff.py`. Son texte, la spécification de B-0446 : en
session cloud, les sessions du compte (`list_sessions`, `mine`) dont le
nom commence par ✋ ou ▶️ et porte « · <dépôt> · », autres qu'elle-même,
non archivées, `status_bucket` à `completed`, qu'aucune tâche programmée
ne vise (`list_triggers`), leur dépôt vérifié (`session_context.sources`
de `get_session`), reçoivent ✅ à la place du signe, le reste du nom
inchangé ; le récap le dit. La note de version, les prompts de mise à
jour.

## Fait quand

- [x] Des tests jouent la garde d'une passation acceptée : ses étapes disent, en français et en anglais, de faire passer à ✅ les sessions terminées dont le nom porte le dépôt du projet, avec les critères de B-0446 ; le dépôt est celui que donne le nom des sessions
