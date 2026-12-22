<!-- socle: couche=backlog zone=publique -->
# T-0353 — Rejouer en CI la mise à jour depuis la première version numérotée

> statut : fait · origine : J-2026-12-22-AD · besoin : B-0500 · lu : backlog@5378f552 · ref : ce commit

Le point 5 de la spécification de B-0500, sur `tests/test_mise_a_jour_rejouee.py` :
le commit qui a publié chaque version se lit dans l'historique de ce dépôt,
sans table à tenir. Avant la fusion de la 0.3.0, aucune n'est publiée : la
mise à jour rejouée reste celle de `MOTEUR_DE_CHESS`.

## Fait quand

- [x] Un test, sur un dépôt construit, trouve le commit qui a publié chaque version numérotée
- [x] La mise à jour se rejoue depuis la première version numérotée et la dernière publiée, dès qu'elles existent
