<!-- socle: couche=backlog zone=publique -->
# B-0441 — Les sessions finies d'une chaîne de passations s'accumulent dans la liste de l'humain : personne ne les archive

> statut : fait · origine : J-2026-12-14-A · lu : backlog@929a2f7e · ref : ce commit

Le retour 2 de chess du 14 décembre (J-2026-12-14-A) : chaque passation
programmée crée une session neuve, et personne n'archive les anciennes ;
Théo en compte environ 150, où il ne retrouve plus laquelle est
laquelle. Sa demande, mot pour mot : « Ok on va mettre l'archivage des
sessions terminées en besoin du socle (sauf si par ex y'a une prochaine
session pas encore lancée mais créée, dans ce cas supprimer toutes les
plus ancienne sauf celle juste avant, comme ça j'ai toujours une session
initialisée sous la main) ».

Vérifié : `socle-handoff` n'archive qu'une session qu'il annule
(`archive_session`) ; rien n'archive les sessions finies. Une session
créée par une passation porte sa créatrice (`parent_session_id`,
`list_sessions` et `get_session`) : la chaîne se remonte sans connaître
le dépôt de chaque session de la liste, qui mêle plusieurs projets.

La spécification, tirée de la demande : à la fin d'une chaîne (la
session suivante créée et programmée, ou plus rien de programmé), la
session archive ses ancêtres dans la chaîne qui sont terminés, et se
garde : elle reste la session initialisée sous la main de l'humain.
Terminée : aucun tour en cours ni en attente de l'humain
(`status_bucket` à `completed`), aucune tâche programmée qui la vise. La
remontée s'arrête au premier ancêtre déjà archivé. Archiver se défait
(`unarchive_session`).

## Satisfait quand

- [x] Après une passation programmée, ou à la fin d'une chaîne, les sessions terminées qui l'ont précédée sont archivées, et la dernière reste
- [x] Une session dont un tour tourne, qui attend l'humain ou qu'une tâche programmée vise n'est pas archivée
