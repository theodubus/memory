<!-- socle: couche=backlog zone=publique -->
# B-0561 — Le rappel du contexte trop lourd se répète à chaque commit, dans une sortie que l'agent coupe ou filtre : un long tour le franchit sans agir

> statut : fait · origine : J-2026-12-30-A · lu : backlog@118634db · ref : J-2026-12-30-B

Vu dans 3D-chess sous la 0.7.0 (issue 248, 3D-chess-B-0021) : un tour de 71 minutes, trois commits, 720 771 jetons, et un lot enchaîné à 617 000 sans que l'agent se demande si changer de
session paie. Le hook avant commit le dit pourtant à chaque commit (B-0526, ADR-0186@7e7739b7). Dans une autre session du même projet, le 29 décembre, l'agent a lu la ligne une fois, puis l'a
retirée de la sortie de tous ses commits suivants (`git commit … 2>&1 | grep -v "^socle — la conv" | tail`). Deux causes : la ligne se répète sans rien apprendre de neuf, et elle passe par la
sortie d'une commande que l'agent coupe à son gré.

## Spécification

1. Le hook avant outil dit le contexte à l'agent quand il lance un `git commit`, par le texte joint au résultat de l'outil (F-0028@684b0cc1) : aucun `tail` ni `grep` ne l'atteint. Rien n'est refusé.
2. Il le dit au passage du seuil d'ADR-0140@ef24a788, puis chaque fois que le contexte a changé de 125 000 jetons depuis la dernière fois : ce que 40 appels relisent alors de plus vaut un
   changement de session, 5 millions de jetons.
3. L'appel d'un sous-agent, que `agent_id` distingue (F-0029@9d18bda8), n'est pas concerné, et n'use pas le palier de la conversation principale.
4. Le hook avant commit ne redit pas ce que le hook avant outil vient de dire ; il garde sa ligne pour un commit que l'autre n'a pas reconnu (un script qui commite).

## Satisfait quand

- [x] dans un long tour, l'agent apprend que sa session coûte trop même s'il coupe ou filtre la sortie de ses commits
- [x] le rappel ne se répète pas tant que le contexte n'a pas grossi de façon qui compte
