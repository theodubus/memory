<!-- socle: couche=backlog zone=publique -->
# B-0525 — Une mise à jour du socle fusionnée pendant qu'une passation attend fait refuser la reprise, comme si une autre session menait le lot

> statut : fait · origine : J-2026-12-24-D · lu : backlog@ffac9497 · ref : D-0381

Vu chez turtle_survival le 21 décembre, rejoué en 0.3.3 (`docs/fabrication/turtle_survival/mise-a-jour-2026-12-24.md`, gêne 1). Une passation attend ; une autre session met le socle
à jour et fusionne ; la reprise est refusée, « une autre session travaille sur le projet », et l'humain doit trancher. C'est le
cas ordinaire de « mets à jour le socle » demandé entre deux sessions d'un lot. Lu dans `juger` (`engine/socle/handoff.py`) :
la branche par défaut y est jugée comme celle de n'importe quelle session.

## Spécification

1. Quand les commits qui font refuser sont dans la branche par défaut, la garde regarde si le lot de la passation y a bougé :
   l'entrée du lot et celles de ses tâches, comparées à l'ancêtre commun de la passation et de la branche par défaut.
   Inchangées, la passation est acceptée ; sinon, le refus reste, tel quel.
2. Sans lot dans l'état que porte la passation, rien ne dit que ce qui attend n'a pas été fait : le refus reste. De même pour
   un commit qui continue la branche de la passation, et quand un squash a déjà porté la passation dans la branche par défaut,
   sa branche encore là. Quand un squash ou un rebase l'y a posée et que sa branche est supprimée, seule la session que nomment
   les commits dit qui les a faits : la même que celle de la passation, ou aucune, et le refus reste.
3. Une autre branche que celle par défaut refuse comme avant, même pour une mise à jour pas encore fusionnée ; sauf quand tous
   ses commits en cause sont déjà dans la branche par défaut : la branche d'une mise à jour fusionnée reste sur l'origine quand
   GitHub refuse à l'agent de la supprimer.
4. Acceptée ainsi, la reprise imprime une étape de plus, juste après le premier commit, qui retire la passation et prend la
   main : fusionner la branche par défaut dans celle de la session, garder les deux côtés d'un conflit de mémoire, relire l'état
   et les instructions changées.

## Modèle de menace

La garde empêche deux sessions de faire le même lot. Une session qui le mène marque le lot en cours, coche ses tâches ou les
clôt : son entrée bouge, et la garde refuse encore. Ce qui passe : une session qui aurait fait le travail du lot et l'aurait
fusionné sans toucher à une seule de ses entrées, ce que les contrôles de fin de tour lui reprochent déjà.

## Satisfait quand

- [x] Une mise à jour du socle fusionnée pendant qu'une passation attend ne bloque plus la reprise du lot
- [x] Un lot mené et fusionné par une autre session fait toujours refuser la reprise
