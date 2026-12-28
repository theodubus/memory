<!-- socle: couche=decisions zone=publique -->
# ADR-0204 — Le hook tient un travail sauté pour passé si un autre a réussi, et dit à l'agent ce qui retient son accord (amende ADR-0199)

> statut : acceptée · date : 2026-12-28 · validation : D-0387@f419ab9a · source : ADR-0199@b6067a7d, D-0390@bfc3f7b6, J-2026-12-28-A@254522e5 · lu : decisions@b12d4e25

## Contexte

Le hook autorise la fusion de la pull request de l'agent quand GitHub dit tous les contrôles du commit réussis (ADR-0199@b6067a7d), et un
travail sauté n'y était pas réussi. Chez chess, dont la CI se lance au push et pour la pull request, avec des travaux réservés à l'une des
deux, chaque commit en porte : le hook n'a jamais donné son accord, sans le dire, et le juge de Claude Code a refusé deux sessions de suite
(issue 231). Théo a validé la règle nouvelle (D-0387@f419ab9a), puis l'écriture de son code (D-0390@bfc3f7b6).

## Décision

1. **Un travail ou une exécution « skipped » ne retient plus l'accord**, si au moins un travail est réussi. En échec, annulé, « neutral », en
   cours ou illisible, il le retient toujours. Un travail sauté parce qu'un autre a échoué est arrêté par cet échec.
2. **`-f merge_method=…` se place avant ou après `-f sha=…`**, une fois au plus : la commande reste comparée en entier.
3. **La commande est la bonne et GitHub la retient : le hook dit pourquoi**, le contrôle et son état, ou la lecture qui manque, à l'agent par
   `additionalContext` et à la trace (`Silence`). Il ne décide rien : Claude Code juge comme sans lui. Les noms des contrôles, que le projet ou une
   application choisit, tiennent sur une ligne bornée. Une commande d'une autre forme, ou hors du mode automatique, ne reçoit rien.

Écarté : tenir « neutral » pour réussi, comme GitHub et l'issue. La revue de code de Claude Code conclut ainsi même quand elle a trouvé des
défauts. À reprendre s'il arrête un projet.

## Conséquences

Une condition mal écrite qui saute un travail utile n'est plus vue ici, ni par le juge de Claude Code, que l'accord remplace ; le modèle de
menace de B-0544@e984e43e le dit. Supposé, pas mesuré : que l'agent reçoive la raison quand Claude Code refuse ensuite l'appel, F-0028@684b0cc1 n'ayant mesuré
que l'appel autorisé ; la trace la garde de toute façon. Se défait en remettant « success » seul dans `controles_reussis`.
