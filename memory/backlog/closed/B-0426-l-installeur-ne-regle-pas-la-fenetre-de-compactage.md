<!-- socle: couche=backlog zone=publique -->
# B-0426 — L'installeur ne règle pas la fenêtre de compactage automatique de Claude Code, que son défaut annoncé à 400 000 jetons placerait au milieu d'un lot

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : D-0264, ce commit

Le retour 5 de chess (J-2026-12-05-A) : Claude Code annonce un
compactage automatique par défaut à 400 000 jetons ; dans un projet
équipé, cette taille ne s'atteint qu'au milieu d'un gros lot, où un
résumé perd ce que la mémoire n'a pas encore reçu. Chess propose que
l'installeur pose `modelSettings.<modèle>.autoCompactWindow` dans
`.claude/settings.json`.

Rangé d'abord en réserve, faute de l'avoir vu : l'agent avait lu le
seuil de 901 600 jetons de la session de l'atelier sans voir sa limite
de contexte de 400 000. Théo le dit fondé (D-0264) : Claude Code la pose
désormais par défaut, et cette session n'a plus que par
`/autocompact 1m`. Vérifié dans la session : la commande écrit
`modelSettings."claude-opus-5-5".autoCompactWindow = 1000000` dans les
réglages de l'utilisateur, `~/.claude/settings.json`, qu'un conteneur
cloud ne garde pas d'une session à l'autre. Reste à vérifier que la même
clé, dans les réglages du projet, vaut pour une session neuve.

## Satisfait quand

- [x] Une session d'un projet équipé ne compacte pas d'elle-même avant la fenêtre entière de son modèle
