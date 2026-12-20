<!-- socle: couche=backlog zone=publique -->
# T-0317 — Une reprise que l'humain demande archive les sessions finies de la chaîne qui a écrit la passation

> statut : fait · origine : J-2026-12-19-J · besoin : B-0469 · ref : D-0313@a61e42d2, J-2026-12-20-D · lu : backlog@01482dd6

Un commit, sur la réponse de Théo à la question qui nomme le test dont la
valeur attendue change : `test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres`
(`tests/test_passation.py`), dont la liste des clés d'étapes gagne
`chaine-d-avant`, après `chaine`. La conception, essayée le 19 décembre
(J-2026-12-19-M) : `sessions.du_commit` lit l'identifiant de la session
cloud dans le trailer `Claude-Session` du commit qui a écrit la passation
(`_ecrite_par` sur la tête du verdict), hors de la session en cours
(`CLAUDE_CODE_REMOTE_SESSION_ID`) ; avec lui, la garde imprime l'étape
`chaine-d-avant`, après `chaine` : demandée par l'humain, la reprise
archive d'abord cette session si elle ne travaille pas (`status_bucket`
`completed`, ou `blocked`, puisqu'elle attendait cette reprise), sans
travail non poussé ni tâche programmée qui la vise, puis ses créatrices
aux conditions de `chaine`. Sans trailer, rien ne change : aucune autre
valeur attendue ne bouge. Une ADR ; une note de version.

## Fait quand

- [x] Un test voit la garde, sur une passation dont le commit nomme sa session, imprimer après `chaine` l'archivage de la chaîne qui l'a écrite, cette session nommée, en français et en anglais ; sans ce trailer, les étapes d'avant
- [x] Le test des conditions d'archivage de la session réveillée par sa tâche programmée passe inchangé
