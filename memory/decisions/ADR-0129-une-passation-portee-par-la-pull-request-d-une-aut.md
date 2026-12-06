<!-- socle: couche=decisions zone=publique -->
# ADR-0129 — Une passation portée par la pull request d'une autre session : la session neuve la fusionne si la politique et son outil le permettent, sinon part sa branche d'elle et n'ouvre la sienne qu'après la fusion par l'humain

> statut : acceptée · date : 2026-12-05 · source : B-0400@a163f694, ADR-0126@5547db05, J-2026-11-30-F@0222afae, J-2026-11-26-AV@6531d951 · lu : decisions@f594002f

## Contexte

Le skill `socle-handoff` dit à la session dont la garde accepte la
passation que son premier commit la retire, poussé aussitôt, et qu'elle
continue la pull request ouverte de sa branche. Quand la passation est
portée par la branche d'une autre session, en session cloud, la session
neuve ne pousse que sur la sienne : elle ne peut faire ni l'un ni l'autre
(B-0400@a163f694, la pull request 328 de chess ; l'atelier sur la #109,
J-2026-11-26-AV@6531d951). Chess et l'atelier ont fusionné la pull request
d'avant, puis retiré la passation sur une branche partie de la branche
par défaut. Depuis ADR-0126@5547db05, la fusion par `gh api` n'est permise
que sur une tête que ce clone a poussée (J-2026-11-30-F@0222afae) : sans
outil GitHub dans la session, cette voie ne passe plus par l'agent.

## Décision

Sur la branche d'une autre session, la pull request reste celle de la
session d'avant :

1. Si la politique permet à l'agent de fusionner et que l'outil GitHub de
   sa session le peut, CI verte sur sa tête, la session la fusionne
   d'abord, puis relance `git fetch --prune origin` et la garde, qui trouve
   la passation sur la branche par défaut : la reprise suit son cours
   ordinaire.
2. Sinon, elle se place sur cette branche, part la sienne d'elle, y retire
   la passation au premier commit, poussé aussitôt, et n'ouvre aucune pull
   request tant que l'autre est ouverte : « Pour toi » demande à l'humain
   de la fusionner, avec son lien ; fusionnée, la session ouvre la sienne,
   qui ne porte plus que ses commits.

Le gabarit de `socle-handoff` le dit, dans les deux langues, et la garde
acceptée imprimera la voie qui s'applique. La section du socle du gabarit
d'`AGENTS.md` ne le redit pas : en français, elle n'a plus sous son
plafond la marge qu'un test lui garde (600 octets), et une phrase de plus
l'y ferait passer.

## Conséquences

Une seule pull request reste ouverte, et la passation se retire au
premier commit de la session dans les deux voies. Sous la politique par
défaut, la voie 2 coûte un geste à l'humain, la fusion qu'il aurait faite
de toute façon. Pour défaire : retirer le paragraphe du skill.
