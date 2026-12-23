<!-- socle: couche=backlog zone=publique -->
# T-0367 — Les citations et l'index de la mémoire privée se jugent contre leur base privée

> statut : fait · origine : J-2026-12-22-BB · besoin : B-0512 · lu : backlog@b22cc2e4 · ref : ce commit

Les points 1 et 2 de la spécification de B-0512 pour `lectures`
(`engine/socle/checks_memory.py`) et pour l'index du dernier commit que donne
`socle show --index`. `_consignes_citees`, dans le même fichier, lit déjà la base
privée.

## Fait quand

- [x] Un test : une citation privée commitée, son entrée changée ensuite, n'est pas refusée ; une citation neuve et fausse l'est
- [x] Un test : la base privée illisible se dit indisponible, sans refus
- [x] Un test : l'index d'un backlog tout privé n'a pas l'empreinte du texte vide, et change avec lui
