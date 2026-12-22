<!-- socle: couche=decisions zone=publique -->
# ADR-0160 — Le hook laisse l'agent corriger le titre et la description d'une pull request du dépôt, et rien d'autre par PATCH

> statut : acceptée · date : 2026-12-22 · source : B-0495@ee078228, T-0345@823a1b13, ADR-0126@5547db05, ADR-0098@3081a5ed, J-2026-12-22-M@f7e5ae45 · lu : decisions@c9c134c6

## Contexte

Le hook refuse tout `PATCH` par `gh api` depuis toujours, et ADR-0126@5547db05
(point 2) l'a redit en ouvrant la seule fusion. Une session cloud n'a que
`gh api` pour joindre GitHub : elle ouvre sa pull request, avec un titre et
une description, puis ne peut plus les corriger. Chez JustCook, la
description disait encore d'attendre une réponse déjà donnée
(J-2026-12-22-M@f7e5ae45), que Théo a lue : le refus à tort, vu en session,
qu'ADR-0098@3081a5ed demande.

## Décision

Le hook laisse passer `gh api -X PATCH
repos/<propriétaire>/<dépôt>/pulls/<n>` quand ces conditions sont réunies :

- le propriétaire et le dépôt, en toutes lettres, sont ceux de l'origine du
  clone, comme pour la fusion ;
- il y a au moins un champ, et chacun est `title` ou `body` ;
- aucun corps n'est lu d'un fichier entier (`--input`), dont le hook ne
  verrait pas les champs ; `-F body=@<fichier>` passe, un texte seul.

Cela vaut sous toute politique, celle qui refuse la fusion comprise :
l'agent a déjà le droit d'ouvrir la pull request avec ces deux textes. Un
terme privé y est refusé comme à l'ouverture. Un autre champ se refuse en
disant la forme qui passe ; tout autre chemin, `PUT` ou `DELETE` reste
refusé comme avant. Le modèle de menace est dans B-0495.

## Conséquences

La description d'une pull request suit le travail, et l'humain n'y lit plus
une demande périmée. Le hook ne sait pas de quelle session est une pull
request : corriger celle d'une autre passe, une règle la réserve, et GitHub
garde l'historique de la description. Se défait en retirant
`correction_par_l_api` de `engine/socle/hooks.py`.
