<!-- socle: couche=backlog zone=publique -->
# B-0493 — Une session que l'humain ouvre sans passation n'archive pas les sessions finies du projet : celle d'avant reste dans sa liste

> statut : ouvert · origine : J-2026-12-22-F · ref : B-0441, B-0480, C-0036@1dd1e2aa · lu : backlog@d2e98810

Relevé par Théo le 22 décembre dans l'atelier (J-2026-12-22-F), une gêne
qu'il nomme lui-même (C-0036@1dd1e2aa) : « Pourquoi ne pas avoir archivé
la session précédente de memory sur ce compte ».

L'archivage des sessions finies (B-0441, B-0469, B-0480) ne vit que dans
les étapes que la garde imprime quand une session reprend une passation.
Une session finie qui n'en laisse pas, parce qu'elle n'attend plus qu'un
message de l'humain, reste dans sa liste : la session qu'il ouvre ensuite
ne lance pas la garde, et n'archive rien.

La règle proposée : au premier tour qui agit d'une session cloud ouverte
sans passation, les sessions finies du projet s'archivent aux conditions
du balayage, mais seulement celles que la plateforme dit `completed`.
Sans passation, rien ne garantit que la session neuve porte la question
qu'une autre, `blocked`, a posée à l'humain : celle-là reste. Où le dire à
l'agent se décide dans le lot : `socle-resume` est à deux octets de sa
marge, et la sortie du démarrage à sa borne.

## Satisfait quand

- [ ] Après le premier tour qui agit d'une session cloud ouverte sans passation, aucune session terminée du projet ne reste non archivée dans la liste de l'humain, hors celles qu'une tâche programmée vise ou qui ont du travail non poussé
- [ ] Une session qui attend une réponse de l'humain n'est pas archivée par une session ouverte sans passation
