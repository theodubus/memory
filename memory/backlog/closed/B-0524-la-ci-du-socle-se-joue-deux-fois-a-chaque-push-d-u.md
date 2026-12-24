<!-- socle: couche=backlog zone=publique -->
# B-0524 — La CI du socle se joue deux fois à chaque push d'une branche qui a sa pull request : un projet privé y paie ses minutes en double

> statut : fait · origine : J-2026-12-24-D · lu : backlog@ffac9497 · ref : J-2026-12-24-S

Vu chez Alarme le 22 décembre (`docs/fabrication/alarme/mise-a-jour-2026-12-22.md`), puis chez turtle_survival le 24
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-24.md`, gêne 3) : le workflow posé se lance pour le push et pour la pull request, sur le même commit. B-0508 portait ce titre et
n'a retiré que l'auto-test et les exécutions dépassées : le doublon est resté. Il coûte le double à un projet privé, et
Alarme a épuisé ses minutes du mois de décembre (Théo, J-2026-12-24-D) : sa CI et sa copie publique attendent le 1er janvier.

## Spécification

1. Le workflow d'un projet sans copie publique se lance au push sur la branche par défaut et sur une étiquette, et pour toute
   pull request. Un push d'une branche qui a la sienne ne le lance donc qu'une fois.
2. Le nom de la branche par défaut s'écrit dans le workflow, que l'installeur rend : GitHub n'accepte pas d'expression à cet
   endroit. Un travail sauté par une condition est écarté : GitHub le compte pour réussi, et la protection de la branche s'y
   tromperait.
3. Un projet à copie publique ne change pas : son seul travail part au push (ADR-0181@b3454be7).
4. Une branche sans pull request n'est plus jugée par la CI avant de l'ouvrir. Une branche jetable ne l'est donc jamais aux
   envois, ce que D-0087@0aa35990 demandait.
5. GitHub ne lance rien pour une pull request en conflit avec sa base : le skill `socle-batch` le dit, là où l'agent attend
   la CI.

## Modèle de menace

La CI arrête ce que les hooks locaux ont laissé passer, avant la fusion. Elle juge toujours chaque commit d'une pull request
et chaque commit de la branche par défaut. Ce qui passe : un commit poussé sur une branche que personne ne propose de fusionner.

## Satisfait quand

- [x] Un push sur une branche qui a sa pull request ouverte ne lance la CI du socle qu'une fois
- [x] Une pull request et la branche par défaut restent jugées à chaque push
