<!-- socle: couche=backlog zone=publique -->
# T-0355 — L'installeur pose l'autorisation de la seule commande de fusion, dans un projet dont la politique permet la fusion par l'agent

> statut : fait · origine : J-2026-12-22-AH · besoin : B-0502 · lu : backlog@ee0ed66b · ref : ce commit

D'abord un essai réel, une session en mode automatique avec la règle, sur une
fusion : la forme de la règle, et si elle suffit. Puis l'installeur la pose
dans `.claude/settings.json` à l'installation et à la mise à jour, selon la
politique, sans toucher aux autorisations du projet. L'atelier la reçoit
aussi, par une demande. À publier en 0.3.1 si aucune note ne demande de
geste.

## Fait quand

- [x] L'essai réel est au journal : la fusion passe sans rien demander avec la règle
- [x] Un test : la règle est posée sous une politique qui permet la fusion, absente sinon, et les autorisations du projet restent telles quelles
