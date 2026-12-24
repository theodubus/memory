<!-- socle: couche=decisions zone=publique -->
# ADR-0187 — La branche par défaut avancée pendant l'attente ne refuse plus une passation dont le lot n'a pas bougé ; la reprise la fusionne, sitôt la passation retirée

> statut : acceptée · date : 2026-12-24 · source : B-0525@88dda8a9, T-0392@ba6c5983, ADR-0130@56d5a577, ADR-0184@79cec73b, J-2026-12-24-D@d1e71341 · lu : decisions@1fdc0692

## Contexte

Une mise à jour du socle fusionnée entre deux sessions d'un lot faisait refuser la reprise (B-0525@88dda8a9). La garde sert à
empêcher deux sessions de faire le même lot ; un commit de mémoire dans la branche par défaut ne dit pas cela à lui seul.

Rejoué sur de vrais dépôts, avant le correctif, trois cas ordinaires refusent : la mise à jour fusionnée, sa branche supprimée ;
la même, sa branche encore sur l'origine ; et la passation fusionnée d'abord, puis une mise à jour partie de la branche par
défaut, où la garde disait à tort que la session d'avant avait continué.

## Décision

1. **Le lot tranche.** Celui que l'état donnait au commit de la passation, et ses tâches, comparés mot pour mot entre l'ancêtre
   commun et la branche par défaut. Un seul texte différent, ou aucun lot, et le refus d'avant reste, au mot près.
2. **Les commits comptent, pas le nom de la branche** : une autre branche dont tous les commits en cause sont dans la branche
   par défaut ne refuse plus. Une seule écriture qui n'y est pas la fait refuser comme avant.
3. **Ce qui vient de la branche de la passation refuse toujours** : un commit qui la continue, la session d'avant n'ayant pas
   réécrit sa passation ; et un squash ou un rebase qui a porté la passation même dans la branche par défaut, sa branche encore
   là, parce que la fusion rendrait à la session la passation qu'elle vient de retirer, ce que le rejeu a montré. Quand un
   squash ou un rebase a posé la passation sur la branche par défaut même, sa suite et le travail d'une autre session s'y
   suivent de la même façon : le trailer `Claude-Session` les distingue, comme au point 4 d'ADR-0184, et un commit qui nomme la
   même session, ou une passation ou un commit qui n'en nomme aucune, refuse.
4. **La garde seule (`--ref`, `--head`) n'en profite pas** (ADR-0130@56d5a577) : elle juge la tête d'une session coupée, pas le
   commit d'une passation, et n'imprime aucune étape ; accepter sans dire de fusionner laisserait un travail en retard.
5. **La fusion suit le premier commit**, qui retire la passation et la pousse : la fenêtre où deux sessions reprendraient la
   même passation reste la plus courte. La garde relancée ensuite dit seulement qu'elle est déjà reprise.

Écartés : accepter tout commit de la branche par défaut, ce que proposait le compte rendu, qui laisserait refaire un lot déjà
mené ; fusionner avant de retirer la passation, qui obligeait la vérification de la session qui part à ignorer un commit de
fusion pas poussé.

## Conséquences

Passe encore ce que dit le modèle de menace du besoin : un lot fait et fusionné sans toucher à aucune de ses entrées. Restent
refusés, du côté strict : la passation fusionnée par squash ou rebase après la mise à jour (ADR-0184@79cec73b, point 4), ou avant,
tant que sa branche existe ; et, posée ainsi sur la branche par défaut, toute avance que ses commits ne signent pas, dont
celle d'un agent qui ne nomme pas sa session. Se défait dans `juger`, en vidant `recus`, et en retirant l'étape des deux gabarits.
