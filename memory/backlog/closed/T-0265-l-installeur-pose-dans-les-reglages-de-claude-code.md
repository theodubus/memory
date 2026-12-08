<!-- socle: couche=backlog zone=publique -->
# T-0265 — L'installeur pose dans les réglages de Claude Code du projet la fenêtre de compactage entière de chaque modèle à 1M qu'emploient ses sessions

> statut : fait · origine : J-2026-12-05-C · besoin : B-0426 · lu : backlog@9e398264 · ref : ce commit

L'installeur, qui gère déjà `.claude/settings.json` (il n'y réécrit que
la clé `hooks`), y pose `modelSettings.<modèle>.autoCompactWindow =
1000000` pour chaque modèle à 1M que les sessions emploient, modèles de
repli compris, sans toucher aux autres clés ; la liste se tient à jour à
chaque version, et la note de version le dit. D'abord, une session neuve
d'un projet ainsi réglé montre que la clé du projet vaut : son seuil de
compactage, que donne `get_session` (`autocompact_state`), à la fenêtre
entière.

## Fait quand

- [x] Un test de l'installeur : la clé posée pour chaque modèle de la liste, les autres réglages gardés
- [x] Une session neuve d'un projet réglé montre le seuil de la fenêtre entière, noté au journal
