<!-- socle: couche=backlog zone=publique -->
# T-0368 — Le hook avant push refuse un verrou dont le commit privé n'est pas sur le dépôt privé distant

> statut : fait · origine : J-2026-12-22-BB · besoin : B-0513 · lu : backlog@b22cc2e4 · ref : ce commit

Le deuxième constat de B-0513, celui qui perd des données. Le refus dit la commande
qui pousse le commit privé, et le skill `socle-private-memory` la donne. Sans réseau
ou sans accès au dépôt privé, il le dit, sans prétendre que le commit y est.

Modèle de menace : il arrête un oubli, jamais un agent qui réécrirait le dépôt privé
après coup.

## Fait quand

- [x] Un test : un push public est refusé tant que le commit du verrou manque au dépôt privé distant, et passe une fois qu'il y est
- [x] Un test, sur une branche déjà poussée qui porte un tel verrou : l'agent en repart (D-0356)
- [x] Son défaut injecté et son témoin sain à l'auto-test
