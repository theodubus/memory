<!-- socle: couche=decisions zone=publique -->
# ADR-0202 — Une session qui n'a pas repris la passation qui attendait apprend à la fin de son tour ce que devient la session d'avant (amende ADR-0159)

> statut : acceptée · date : 2026-12-28 · source : B-0550@0b682231, T-0423@af51bb8c, ADR-0159@04d400ba, ADR-0148@bb512df0, J-2026-12-28-D@235ef1e4 · lu : decisions@d160de77

## Contexte

Le rappel de `socle session-title running` se tait quand une passation attend : la garde donne ses étapes à qui la reprend
(ADR-0159@04d400ba). Une session ouverte pour autre chose n'apprend donc rien. Chez turtle_survival, elle est partie de la branche de la
session d'avant, a réécrit sa passation, et l'a laissée ouverte ; l'humain l'a relevé (issue 235).

## Décision

`socle session-title`, sous un autre statut que `running`, dit une fois par session ce que devient la session qui a écrit la passation :

1. **La tête locale contient cette passation**, telle quelle ou réécrite depuis par la session en cours : elle porte ce travail, et archive
   l'autre session, si aucun tour n'y tourne et qu'aucune tâche programmée ne la vise.
2. **La tête locale ne la contient pas** : elle laisse l'autre session à celle qui reprendra la passation, et le récap le dit à l'humain,
   avec son lien, même quand elle a déjà poussé sa propre passation.
3. **Rien** quand la passation a été retirée, donc reprise, sur l'origine ou dans ce clone (son journal de références), quand elle a été écrite après le départ de la session, quand son commit ne nomme
   pas sa session, ou hors du cloud.

La fin du tour, et non son début : au premier appel, rien ne dit encore si la session reprendra la passation, et le silence de `running`
reste ce que ses tests affirment.

Une condition de plus que la reprise, la tâche programmée (ADR-0148@bb512df0) : celle qui reprend prend à son compte ce que l'autre
attendait encore ; celle-ci, non.

Écarté : la règle générale des sessions terminées, qui ne nomme pas laquelle, et que B-0552@f65b87d3 trouve bornée aux dix dernières du compte.

## Conséquences

Une session partie de la branche par défaut après la fusion archive la session qui attend sa suite programmée : la suite la trouvera archivée,
ce que son étape admet. Se défait en retirant `handoff.session_d_avant` et son appel dans `cmd_session_title`.
