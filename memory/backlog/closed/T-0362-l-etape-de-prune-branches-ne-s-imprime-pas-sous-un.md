<!-- socle: couche=backlog zone=publique -->
# T-0362 — L'étape de prune-branches ne s'imprime pas sous une politique qui la coupe

> statut : fait · origine : J-2026-12-22-AO · besoin : B-0511 · lu : backlog@5d77ef5d · ref : ce commit

`etapes` (`engine/socle/handoff.py`) choisit l'étape `prune` ou
`prune-apres-fusion` sans regarder `branches.active`. La note de version dit
le réglage à qui a une consigne contre la suppression.

## Fait quand

- [x] Un test : `prune_branches = false`, aucune des deux étapes ne s'imprime ; sans le réglage, elles restent
