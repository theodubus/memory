<!-- socle: couche=backlog zone=publique -->
# B-0420 — L'ordre des jalons qui n'attendent que le même se choisit par leur identifiant, sans le dire, et oriente les tâches prêtes

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : ce commit

Le retour 6 de chess (J-2026-12-05-A), vu le 3 décembre et relevé par
l'humain. Deux jalons ne s'ordonnent que si l'un attend l'autre
(`après`, qui bloque) ; une priorité sur un jalon est refusée. Des
jalons qui n'attendent que le même se rangent par identifiant
(`Graphe.dans_l_ordre`, `engine/socle/memory.py`), et cet ordre choisit
le prochain jalon, dont les tâches prêtes passent d'abord : chez chess,
la feuille de route montrait quatre jalons sous « Ensuite », par
numéro, lus par l'humain comme la suite décidée, quand la tâche prête
venait du troisième.
Pour les lots, `alertes()` dit déjà que leur ordre est choisi par leur
identifiant ; rien de tel pour les jalons.

La conception n'est pas tranchée : un rang des jalons qui ordonne sans
bloquer, la priorité admise sur un jalon, ou l'alerte des lots étendue
aux jalons. Sa question d'intention se pose à Théo avant sa tâche.

## Satisfait quand

- [x] Un ordre de jalons que personne n'a choisi ne se montre pas comme décidé dans la feuille de route
- [x] L'humain ordonne deux jalons indépendants sans que l'un bloque l'autre
