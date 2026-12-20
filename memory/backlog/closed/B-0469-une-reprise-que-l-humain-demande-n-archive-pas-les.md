<!-- socle: couche=backlog zone=publique -->
# B-0469 — Une reprise que l'humain demande n'archive pas les sessions finies de la chaîne d'avant : seule la session réveillée par sa tâche programmée remonte sa chaîne

> statut : fait · origine : J-2026-12-19-J · ref : B-0441, T-0317 · lu : backlog@380ac451

Le constat 24 de chess (`docs/fabrication/chess/retours-2026-12-19.md`),
vu en usage réel le 18 décembre, et que Théo a relevé lui-même chez
chess : « Pourquoi tu n'as pas archivé les sessions précédentes ? »,
une gêne qu'il nomme (C-0036@1dd1e2aa). La chaîne de la veille s'était
arrêtée à sa borne ; Théo a demandé la reprise dans une session neuve,
et les deux sessions finies de la chaîne sont restées non archivées,
seulement passées à ✅.

Vérifié dans le moteur : l'étape « Chaîne » de la garde
(`engine/socle/templates/handoff-steps.md`) n'archive que « réveillée
par elle », la tâche programmée, de créatrice en créatrice
(`parent_session_id`) depuis la session elle-même. Une session que
l'humain ouvre n'a pas de créatrice : elle n'archive rien, et la chaîne
d'avant n'est plus atteinte par aucune remontée. B-0441 voulait pourtant
l'archivage « à la fin d'une chaîne (la session suivante créée et
programmée, ou plus rien de programmé) » ; la reprise au prompt à
copier, la fin la plus courante d'une chaîne, y échappe.

Chess propose qu'une reprise que l'humain demande parte de la session
qui a écrit la passation et archive sa chaîne aux mêmes conditions. Le
commit qui écrit la passation la nomme déjà, dans son trailer
`Claude-Session` ; la passation pourrait aussi porter son identifiant.
À trancher dans le lot qui le prend, par une ADR : par où la garde
connaît cette session, et si celle qui attendait l'humain (« écrire
« reprends » dans une session neuve », `status_bucket` à `blocked`)
s'archive, puisque l'humain vient de faire ce qu'elle attendait. Ce qui
ne change pas : une session qui travaille, a du travail non poussé ou
qu'une tâche programmée vise reste, et la session qui reprend se garde.

## Satisfait quand

- [x] Après une reprise que l'humain demande sur une passation, les sessions finies de la chaîne qui l'a écrite sont archivées, aux conditions de la reprise programmée
- [x] Une session qui travaille, a du travail non poussé ou qu'une tâche programmée vise n'est toujours pas archivée
