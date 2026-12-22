<!-- socle: couche=backlog zone=publique -->
# T-0354 — Le reste de gabarit d'une entrée déjà poussée se remplit ou se retire, tout autre texte restant en ajout seul

> statut : fait · origine : J-2026-12-22-AE · besoin : B-0501 · lu : backlog@5378f552 · ref : ce commit

`memoire.ajout-seul` laisse remplacer ou retirer, dans une entrée que la base
a encore à son gabarit, ce que `socle new` y avait posé, et rien d'autre
(ADR-0165). Vaut pour le journal, une décision, une consigne et un fait.

## Fait quand

- [x] Un test : le trou qui précède le vrai texte se retire, et le vrai texte ne se réécrit toujours pas
- [x] Un témoin de l'auto-test : l'entrée poussée avec son trou, corrigée, passe le commit et la CI
