<!-- socle: couche=backlog zone=publique -->
# B-0426 — L'installeur ne règle pas la fenêtre de compactage automatique de Claude Code, que son défaut annoncé à 400 000 jetons placerait au milieu d'un lot

> statut : ouvert · origine : J-2026-12-05-A · lu : backlog@c68c35ac · réserve : pas vu : le défaut à 400 000 jetons n'est arrivé ni chez chess ni dans l'atelier le 5 décembre, et l'ordre des réglages n'est pas vérifié ; revient quand une session le montre · trié : L-0066

Le retour 5 de chess (J-2026-12-05-A) : Claude Code annonce un
compactage automatique par défaut à 400 000 jetons ; dans un projet
équipé, cette taille ne s'atteint qu'au milieu d'un gros lot, où un
résumé perd ce que la mémoire n'a pas encore reçu. Chess propose que
l'installeur pose `modelSettings.<modèle>.autoCompactWindow` dans
`.claude/settings.json`. Pas vu : le 5 décembre, la session de
l'atelier avait encore un seuil de 901 600 jetons (fenêtre de 980 000,
source « model-default ») ; l'ordre des trois réglages et la clé d'un
modèle à suffixe ne sont pas vérifiés.

## Satisfait quand

- [ ] Une session d'un projet équipé ne compacte pas d'elle-même avant la fenêtre entière de son modèle
