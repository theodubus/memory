<!-- socle: couche=backlog zone=publique -->
# B-0550 — Une session ouverte pour autre chose qu'une reprise, pendant qu'une passation attend, laisse ouverte la session d'avant, et rien ne le lui rappelle

> statut : fait · origine : J-2026-12-28-D · ref : ADR-0159, C-0036@1dd1e2aa, ce commit · lu : backlog@507e081d

turtle_survival-B-0049 (issue 235), vu en 0.6.0 : une passation attendait sur la branche de la session d'avant ; l'humain a ouvert une
session neuve et y a écrit « mets à jour le socle ». L'agent est parti de cette branche, a réécrit la passation et ouvert sa pull
request. La session d'avant, au repos et tout poussé, est restée dans la liste : « tu as oublié d'archiver la session precedente ».

Fondé, lu dans `archivage_sans_passation` (`engine/socle/handoff.py`) : le rappel de `session-title running` se tait quand une passation
attend, la garde donnant ses étapes à qui la reprend. Une session qui ne la reprend pas ne reçoit donc rien. Une gêne que l'humain
nomme : elle ne va pas en réserve.

## Satisfait quand

- [x] une session qui porte le travail de celle d'avant, sans avoir repris sa passation, l'archive aux conditions de la reprise
- [x] une session qui ne le porte pas laisse la passation en attente, et dit à l'humain quelle session elle laisse ouverte
