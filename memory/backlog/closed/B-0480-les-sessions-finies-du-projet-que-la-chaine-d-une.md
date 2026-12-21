<!-- socle: couche=backlog zone=publique -->
# B-0480 — Les sessions finies du projet que la chaîne d'une reprise n'atteint plus restent dans la liste de l'humain : l'étape qui les passe à ✅ ne les archive pas

> statut : fait · origine : J-2026-12-21-F · ref : B-0441, B-0469, ADR-0148, C-0036@1dd1e2aa, J-2026-12-21-V · lu : backlog@6066685d

Vu en usage réel le 21 décembre (J-2026-12-21-F), une gêne que Théo
nomme lui-même (C-0036@1dd1e2aa) : « Tu n'as archivé que la session
précédente / Le besoin qui consiste a renommer le statut ET d'archiver
les vieilles sessions précédentes n'est pas rempli ? ».

La reprise archive par remontée de chaîne : de créatrice en créatrice
(`chaine`), et depuis la session qui a écrit la passation, que nomme le
trailer `Claude-Session` de son commit (`chaine-d-avant`, ADR-0148).
Quand la remontée casse, rien ne rattrape les sessions qu'elle n'atteint
plus : deux fois, le 20 décembre, la session du trailer était
introuvable (`get_session` : non trouvée), et la chaîne d'avant est
restée dans la liste de Théo. L'étape `renommer`, qui balaie pourtant
les sessions du projet, les passe de ✋ ou ▶️ à ✅ sans les archiver. Le
besoin de B-0441, ne garder dans la liste que la dernière session, n'est
pas tenu.

La correction, que l'intention de Théo tranche : l'étape `renommer`
archive aussi, aux conditions de la chaîne (ne travaille pas, sans
travail non poussé, aucune tâche programmée qui la vise), les sessions
finies du projet qu'elle trouve, à ✅ déjà ou qu'elle y passe ; le récap
nomme celles qu'elle garde pour du travail non poussé, que l'humain
seul peut décider d'archiver.

## Satisfait quand

- [x] Après une reprise, aucune session finie du projet ne reste non archivée dans la liste de l'humain, que la chaîne l'atteigne ou non, hors celles qui travaillent, qu'une tâche programmée vise ou qui ont du travail non poussé, que le récap nomme
