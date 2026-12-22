<!-- socle: couche=backlog zone=publique -->
# T-0352 — L'état d'un projet dit, au démarrage, qu'une version qui vaut la peine est sortie

> statut : fait · origine : J-2026-12-22-AD · besoin : B-0500 · lu : backlog@5378f552 · ref : ce commit

Le point 4 de la spécification de B-0500. Un projet sans origine en ligne,
comme ceux des tests et de l'auto-test, ne demande rien au réseau ; le mode
amont non plus. La suite de tests ne lit jamais le vrai dépôt public.

## Fait quand

- [x] Un test, contre un dépôt nu étiqueté : une version qui vaut la peine se dit parmi ce qui demande d'agir, une version de corrections parmi ce qui informe, rien à jour ni sans réponse
- [x] Un test : ni le mode amont, ni un projet sans origine en ligne ne lancent la requête
