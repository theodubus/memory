<!-- socle: couche=backlog zone=publique -->
# T-0356 — La remise en état passe pour les fichiers que ne citent que des demandes jamais poussées

> statut : fait · origine : J-2026-12-22-AJ · besoin : B-0503 · lu : backlog@b716951d · ref : ce commit

La condition s'ajoute là où le hook cherche la demande qui épargne un fichier.
Preuve pour toucher au hook (ADR-0098@3081a5ed) : le refus de
turtle_survival, et celui de JustCook.

## Fait quand

- [x] Un test : le fichier que cite une demande jamais poussée se remet, celui d'une demande poussée ou répondue non
