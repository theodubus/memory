<!-- socle: couche=backlog zone=publique -->
# B-0493 — Une session que l'humain ouvre sans passation n'archive pas les sessions finies du projet : celle d'avant reste dans sa liste

> statut : fait · pour : humain · origine : J-2026-12-22-F · ref : B-0441, B-0480, C-0036@1dd1e2aa, D-0368 · lu : backlog@d2e98810

Relevé par Théo le 22 décembre dans l'atelier (J-2026-12-22-F), une gêne
qu'il nomme lui-même (C-0036@1dd1e2aa) : « Pourquoi ne pas avoir archivé
la session précédente de memory sur ce compte ».

L'archivage des sessions finies (B-0441, B-0469, B-0480) ne vit que dans
les étapes que la garde imprime quand une session reprend une passation.
La session du 21 décembre était finie et renvoyait Théo vers une session
neuve (« La suivante triera tes comptes rendus »), sans passation
(J-2026-12-22-H, qui corrige J-2026-12-22-F). Deux manques :

1. la session qui finit : `socle-request` (« Attendre la réponse ») et
   `socle-batch` (« Changer de session ») ne demandent une passation que
   pour la réponse à une demande ou à une question, pas quand une session
   finie renvoie l'humain vers une session neuve ;
2. la session qui s'ouvre : elle ne lance la garde que sur un premier
   message qui demande de reprendre. Théo a collé ses comptes rendus : même
   avec une passation, rien n'aurait été lu, ni archivé.

La règle proposée : au premier tour qui agit d'une session cloud ouverte
sans passation, les sessions finies du projet s'archivent aux conditions
du balayage, mais seulement celles que la plateforme dit `completed`.
Sans passation, rien ne garantit que la session neuve porte la question
qu'une autre, `blocked`, a posée à l'humain : celle-là reste. Où le dire à
l'agent se décide dans le lot : `socle-resume` est à deux octets de sa
marge, et la sortie du démarrage à sa borne.

La correction est livrée (T-0344, ADR-0159). Le geste de Théo : la
prochaine fois qu'il ouvre une session sans « reprends », ici ou dans un
projet mis à jour, dire si la session finie d'avant a quitté sa liste.

**Tenu pour fait par Théo le 23 décembre** (D-0368), la correction étant livrée et le cas très
rare : les deux critères sont cochés sur sa parole, pas sur une session qui l'aurait montré. Il
avertira si la gêne revient.

## Satisfait quand

- [x] Après le premier tour qui agit d'une session cloud ouverte sans passation, aucune session terminée du projet ne reste non archivée dans la liste de l'humain, hors celles qu'une tâche programmée vise ou qui ont du travail non poussé
- [x] Une session qui attend une réponse de l'humain n'est pas archivée par une session ouverte sans passation
