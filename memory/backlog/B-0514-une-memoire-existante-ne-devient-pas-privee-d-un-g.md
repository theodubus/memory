<!-- socle: couche=backlog zone=publique -->
# B-0514 — Une mémoire existante ne devient pas privée d'un geste : une entrée à la fois, sous un numéro neuf, sans les demandes ni les consignes

> statut : ouvert · origine : J-2026-12-22-BB · ref : D-0355 · lu : backlog@b22cc2e4

Point 3 de `docs/fabrication/alarme/memoire-privee-2026-12-22.md`, lu dans le code
(`engine/socle/move.py`), pas rejoué. Alarme a dû convertir par un script 170
fichiers et 30 demandes répondues.

Ce qui y a marché : un `P` devant chaque identifiant, le numéro gardé ; la zone de
chaque fichier ; un commit de l'ancien dépôt, cité comme preuve, devenu du texte ;
l'empreinte de chaque réponse recalculée, puisque sa demande cite des identifiants ;
les mots de l'humain intacts.

À spécifier avant son code : ce que la commande écrit d'un fichier protégé, les
réponses de l'humain, et qui la lance.

## Satisfait quand

- [ ] Une commande rend privée toute la mémoire d'un projet, les mots de l'humain intacts, et les contrôles passent aussitôt
