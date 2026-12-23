<!-- socle: couche=backlog zone=publique -->
# T-0371 — La commande qui convertit une mémoire existante en mémoire privée

> statut : fait · origine : J-2026-12-23-E · besoin : B-0514 · lu : backlog@159bfcde · ref : ce commit

La spécification de B-0514, son point 3 tranché par Théo (D-0359@e33b3844) : l'agent la lance,
une seule fois, sous une demande validée qui la nomme.

## Fait quand

- [x] Un test : une mémoire convertie, demandes et consignes comprises, passe les contrôles
- [x] Un test : chaque réponse de l'humain garde mot pour mot sa réponse, sa citation, sa date et son auteur ; sinon rien n'est écrit
- [x] Un défaut injecté : lancée sans la demande validée, elle refuse ; son témoin sain passe
