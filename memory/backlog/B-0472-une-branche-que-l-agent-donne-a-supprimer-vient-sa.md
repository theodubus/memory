<!-- socle: couche=backlog zone=publique -->
# B-0472 — Une branche que l'agent donne à supprimer vient sans le lien de la page des branches du dépôt, que l'humain doit chercher

> statut : ouvert · origine : J-2026-12-20-F · ref : C-0041@f39ac7aa, C-0018@9386292f, C-0025@76701895, B-0112, C-0036@1dd1e2aa · lu : backlog@0c558718

Théo, mot pour mot, le 20 décembre, sur le récap qui lui donnait deux
branches à supprimer par leur nom seul : « Tu as (encore) oublié de me
donner la page des branches en me disant de supprimer, c'est une gene
deja signalée chez chess (et ici aussi je crois) ». Une gêne qu'il nomme
(C-0036@1dd1e2aa), vue chez chess et ici.

Vérifié : ni l'état, ni `socle prune-branches`, qui donne à l'humain la
branche que l'origine refuse de supprimer, ni le skill `socle-batch`
n'impriment l'adresse de la page des branches
(`https://github.com/<propriétaire>/<dépôt>/branches`), que l'agent
recopierait ; B-0112 la voulait déjà pour une branche inactive. La
consigne C-0041@f39ac7aa couvre l'agent de l'atelier ; un projet installé n'a
qu'elle, s'il l'écrit lui-même.

## Satisfait quand

- [ ] Une branche que l'agent d'un projet installé donne à supprimer à l'humain vient avec le lien de la page des branches du dépôt
