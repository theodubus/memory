<!-- socle: couche=backlog zone=publique -->
# T-0370 — Le hook laisse l'agent pousser la branche principale du dépôt privé de la mémoire, sous toutes les formes de la commande

> statut : fait · origine : J-2026-12-23-E · besoin : B-0513 · lu : backlog@159bfcde · ref : ce commit

Ce que Théo a tranché (D-0358@842368eb) : l'agent pousse seul la branche principale du dépôt
privé, et elle seule. Aujourd'hui, le hook refuse `git -C` suivi de la zone privée et
de `push origin main`, et laisse passer la même poussée écrite autrement. Le push
forcé et la suppression y restent refusés, comme toute autre branche par défaut.
Le lot touche le hook de l'agent : la preuve qu'exige ADR-0098 est le retour d'Alarme,
point 9 de `docs/fabrication/alarme/memoire-privee-2026-12-22.md`.

Avec elle, dire quand la branche principale avance (à la fusion de la branche publique
du même nom, sans doute), et l'écrire dans le skill `socle-private-memory`.

## Fait quand

- [x] Un test : la poussée de la branche principale du dépôt privé passe, sous chaque forme de la commande
- [x] Un test : la même vers le dépôt public, et tout push forcé vers le privé, restent refusés
