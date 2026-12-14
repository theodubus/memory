<!-- socle: couche=backlog zone=publique -->
# B-0445 — Une branche dont tout le contenu est déjà dans la branche par défaut, arrivé par un autre commit, ne revient pas à l'humain comme supprimable

> statut : fait · origine : J-2026-12-14-A · priorité : basse · lu : backlog@929a2f7e · ref : ce commit

Le second cas du retour 6 de chess du 14 décembre (J-2026-12-14-A) : ses
branches de réseaux portent chacune le commit de leur séance, absent de
la branche par défaut, quand chacun de leurs fichiers y est, identique,
arrivé par un autre commit. Chess applique de son côté, à la décision de
Théo, un critère de contenu.

Vérifié : `branches_a_supprimer` (`engine/socle/human.py`) ne compte
contenue qu'une branche dont tous les commits sont dans la branche par
défaut. Une telle branche revient à l'humain au plus comme inactive,
après sept jours (`branches_inactives`), « à livrer ou à abandonner » :
il doit vérifier lui-même que rien ne s'y perd. De même une branche
fusionnée par squash.

La suppression par l'agent (`socle prune-branches`, ADR-0114) reste
jugée sur les commits : ce besoin ne change que ce que l'état dit à
l'humain.

Le premier cas du même retour, `keep_branches` qui garde par son nom des
branches des sessions de chess au même préfixe que celles de `ui/`, est
écarté : la politique garde ce que l'humain nomme, et l'exception
proposée (signaler une branche gardée qui ne touche pas les chemins
tiers) signalerait aussi une branche de version gardée exprès.

## Satisfait quand

- [x] Une branche distante dont chaque fichier changé depuis sa base est identique dans la branche par défaut revient à l'humain comme supprimable, en le disant
- [x] Une branche dont un fichier diffère de la branche par défaut reste jugée comme avant
