<!-- socle: couche=decisions zone=publique -->
# ADR-0130 — La revue de L-0068 complète ADR-0128 et ADR-0129 : un tour n'arme ses réveils qu'en laissant du travail à reprendre, la garde de la reprise ne dit pas « la session d'avant », la pull request d'une autre session se fusionne aux conditions de socle-batch

> statut : acceptée · date : 2026-12-06 · source : ADR-0128@a0e46e2f, ADR-0129@c3827e0e, L-0068@7b1470ca, T-0255@c2da5913, T-0264@3bcc750c, T-0266@21865121, T-0267@3671e750, B-0412@cf6ac802, D-0174@95b3c303, D-0235@2eec26f8, ADR-0110@5263f8fb · lu : decisions@eee3fe9a

## Contexte

La revue adversariale de L-0068@7b1470ca (passe 1, le 5 décembre) relève
cinq bloquants dans trois tâches déjà poussées ; ADR-0128@a0e46e2f et
ADR-0129@c3827e0e, poussées, ne se réécrivent pas.

1. T-0264@3bcc750c : `juger` (`engine/socle/handoff.py`) sert aussi la
   garde de la reprise après une limite d'usage (`check --ref --head`),
   dont la tête est celle de la session avant son `git fetch`, pas le
   commit d'une passation. Une branche partie d'elle y était dite « la
   session d'avant a continué après sa passation » : faux.
2. T-0266@21865121, première voie : la fusion de la pull request d'une
   autre session ne demandait que la CI verte, quand `socle-batch` exige
   aussi la revue faite et aucune demande en attente ; et le skill disait
   que cette pull request « reste celle de la session d'avant », quand
   D-0174@95b3c303 la donne à la session dont la garde accepte la
   passation.
3. T-0266, seconde voie : rien n'empêchait `prune-branches` avant la
   fusion de l'autre pull request, alors que T-0267@3671e750 l'imprimera
   comme une étape de la reprise.
4. T-0255@c2da5913 : au réveil qui ne reprend pas, le réveil restant
   restait, même sans rien à reprendre, contre la règle de la fin de tour
   d'ADR-0128.
5. T-0255 : « Quand » armait les réveils à chaque tour qui agit ; avec le
   retrait à la fin du tour qui attend l'humain, chaque échange d'une
   séance aurait coûté deux appels d'outil, la dépense que le point 6 de
   D-0235@2eec26f8 avait retirée.

## Décision

1. `juger` reçoit `passation`, vrai seulement depuis `trouver` : le refus
   qui nomme le commit de la passation ne s'écrit que là ; la garde de la
   reprise garde le refus d'une autre session. Son texte ne change pas :
   les tests de T-0264, déjà poussés sur la branche, le figent, et le
   changer demanderait une validation de Théo. Le relecteur proposait d'y
   dire aussi l'autre cause possible, une session partie, sans la
   reprendre, du travail de la passation ; un cas imaginé, que le refus
   arrête de toute façon : écarté.
2. La pull request d'une autre session devient celle de la session
   neuve, sans qu'elle y pousse ; elle ne la fusionne qu'aux conditions de
   `socle-batch`, sinon la seconde voie.
3. Dans la seconde voie, ni pull request ni `prune-branches` avant la
   fusion de l'autre.
4. Au réveil qui ne reprend pas, le réveil restant ne reste que s'il
   reste du travail à reprendre, sinon il se retire.
5. Un tour n'arme le réveil qui manque que s'il laisse du travail à
   reprendre : il mène un lot, lance un sous-agent ou une commande en
   arrière-plan, ou attend une CI.

Les phrases des tests qui suivent ces gabarits changent avec eux
(ADR-0110@5263f8fb) ; les notes de version e, g et h du 5 décembre, pas
encore distribuées, le disent.

## Conséquences

Une séance d'échanges avec l'humain hors d'un lot n'arme ni ne retire
aucun réveil ; un tour d'un lot que coupe une limite reprend comme avant.
Un tour qui agit hors d'un lot, sans attente, et que coupe une limite, ne
reprend pas seul : l'humain le relance, comme avant D-0235. Pour défaire :
rendre au skill ses phrases d'avant, et retirer `passation` de `juger`.
