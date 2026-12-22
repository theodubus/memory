<!-- socle: couche=decisions zone=publique -->
# ADR-0168 — Un échec de fin de tour déjà dit à l'humain ne bloque plus les tours suivants de la session, tant que rien ne change

> statut : acceptée · date : 2026-12-22 · validation : D-0352@90d029d1 · source : B-0504@0fbce245, ADR-0061@514e0797, ADR-0098@3081a5ed, J-2026-12-22-AJ@7fadad6c · lu : decisions@d5d77480

## Contexte

ADR-0061@514e0797 laisse finir une relance que rien n'a changée, mais fait
bloquer de nouveau le premier arrêt du tour suivant. Chez turtle_survival, le
22 décembre, Théo avait demandé à l'agent d'attendre, sur un échec que l'agent
ne pouvait pas corriger : à chaque tour, le blocage lui a fait répéter son
message (B-0504@0fbce245). C'est la preuve qu'ADR-0098@3081a5ed exige.

## Décision

1. Le compteur des échecs de la session retient, avec la signature de l'échec
   (l'arbre et les contrôles en échec), que l'humain en a reçu le rapport : à
   la relance inchangée, et à l'escalade.
2. Tant que la signature ne change pas, les tours suivants de la même session
   ne bloquent plus. Le rapport va à l'humain à chaque fin de tour, avec les
   avertissements du tour.
3. L'arbre ou les contrôles en échec changés, le tour bloque comme avant, et le
   compte des tentatives continue ; après une escalade, il repart de zéro. Un
   échec bloqué sans relance, un tour interrompu, n'est pas encore dit. Une
   autre session a sa propre chance de corriger.

Cela remplace la fin du point 2 d'ADR-0061@514e0797 : « Le premier arrêt du
tour suivant bloque de nouveau ». Le reste en tient. Théo a validé le changement
de la seule valeur attendue qui l'affirmait (D-0352@90d029d1).

## Conséquences

Une session qui attend l'humain sur un échec ne lui répète plus son message.
Un agent qui pourrait corriger au tour suivant n'y est plus poussé par ce
blocage ; le commit, le push et la CI refusent toujours. En session cloud,
Claude Code a son propre contrôle de fin de tour, sur ce qui n'est ni commité
ni poussé, que cette décision ne règle pas.

Se défait en retirant `DIT` de `hooks.stop`.
