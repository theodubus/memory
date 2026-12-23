<!-- socle: couche=backlog zone=publique -->
# T-0379 — Retirer du moteur, du guide et des skills les deux modes de mémoire privée, et garder le contrôle des termes privés

> statut : fait · origine : J-2026-12-23-AI · besoin : B-0519 · ref : D-0369, ce commit · lu : backlog@90fd186f

La mesure est dans B-0519, l'accord de Théo dans D-0369, pour les deux modes : le second dépôt et la
mémoire chiffrée. Part de `main`, la pull request 206 fusionnée.

D'abord l'inventaire : ce que lisent `private.py`, `private_setup.py`, `conversion.py` et `move.py`, et ce
qu'ils ont posé ailleurs (l'installeur, le hook, l'état, la CI posée, les skills, l'auto-test). Ce qui
sert au contrôle des termes privés reste. Une ADR dit le retrait et ce qu'elle remplace (ADR-0013 et celles
qui la suivent). Un projet dont la politique nomme encore un mode retiré doit l'apprendre par un message,
pas par un plantage. Les tests supprimés et les garde-fous retirés se nomment dans une demande, que Théo
valide avant la fusion : il l'attend.

## Fait quand

- [x] Plus aucune commande, aucun contrôle, aucun skill ni aucune page du guide ne propose les deux modes
- [x] Un projet sans mémoire privée passe ses contrôles et sa mise à jour sans rien voir changer
- [x] Un projet dont la politique nomme un mode retiré reçoit un message qui dit quoi faire
- [x] Le contrôle des termes privés garde ses tests
