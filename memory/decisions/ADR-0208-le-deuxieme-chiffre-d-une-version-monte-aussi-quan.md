<!-- socle: couche=decisions zone=publique -->
# ADR-0208 — Le deuxième chiffre d'une version monte aussi quand elle répare un contrôle qui laissait passer en silence, ou un défaut qui gêne chaque session

> statut : acceptée · date : 2027-01-01 · source : B-0568@20d082c4, D-0400@73f3cd2f, ADR-0164@11f56b39, ADR-0200@d7e8dca3 · lu : decisions@588d325b

## Contexte

ADR-0164@11f56b39 fait monter le deuxième chiffre quand une note demande un geste, ou quand la version « vaut la peine », ce dont l'agent juge. De la
0.7.1 à la 0.7.5, il n'a pesé que le geste. Trois de ces versions réparaient pourtant un contrôle muet : un commit parti sans contrôle, un plafond de
mutation écrit trop haut, une valeur attendue changée sans refus (B-0568@20d082c4). L'état d'un projet resté en 0.7.0 les disait de simples
corrections, « rien à en dire à l'humain ». Un contrôle muet est le seul défaut que le projet ne peut pas voir lui-même. Théo retient la règle
(D-0400@73f3cd2f).

## Décision

Une version vaut toujours la peine, et son deuxième chiffre monte, dans deux cas de plus que le geste demandé :

1. elle répare un contrôle qui laissait passer sans un mot ce qu'il doit arrêter ou dire ;
2. elle répare un défaut qui gênait chaque session d'un projet.

La règle s'écrit dans l'en-tête des notes de version, en français et en anglais, où l'agent de l'atelier la lit en choisissant le numéro. La première
version à la suivre est celle qui répare la lecture des tests paramétrés.

Écartés : faire monter le chiffre à chaque correction, la ligne dite dans chaque récap (ADR-0200@d7e8dca3) perdant alors son sens ; un champ par note
d'où le numéro se déduirait, un format de plus pour un choix fait une fois par version ; renuméroter les versions déjà publiées.

## Conséquences

Un projet resté en 0.7.x apprend par son état qu'une mise à jour vaut la peine. Le jugement reste à l'agent, aucun test ne lisant dans une note qu'un
contrôle était muet. Si les lignes de mise à jour deviennent fréquentes, c'est que des contrôles muets le sont : la cause est là, pas dans la règle.
Se défait en retirant la phrase de l'en-tête des deux fichiers de notes.
