<!-- socle: couche=backlog zone=publique -->
# T-0246 — socle consumption dit « aucun » sous chaque refus et chaque table vide

> statut : fait · origine : J-2026-11-29-AF · besoin : B-0404 · lu : backlog@4c9c2114 · ref : ce commit

`socle consumption` imprime ses deux lignes de refus à zéro, et sous le
titre de la table des fenêtres closes, une ligne « aucune » quand elle
est vide. Avec sa note de version, française et anglaise.

## Fait quand

- [x] un test lance la commande sur une transcription sans refus ni fenêtre close et y lit les deux refus à zéro et la table « aucune »
