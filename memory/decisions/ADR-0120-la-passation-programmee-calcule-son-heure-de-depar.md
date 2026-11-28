<!-- socle: couche=decisions zone=publique -->
# ADR-0120 — La passation programmée calcule son heure de départ sur l'utilisation des deux fenêtres que l'agent lui passe et le coût des derniers lots, que socle start et socle close inscrivent sur la ligne du lot

> statut : acceptée · date : 2026-11-28 · source : D-0245@49b68464, B-0389@99ae998d, T-0232@88670832, ADR-0117@287f443f · lu : decisions@16e51d96

## Contexte

Le skill `socle-handoff` dit qu'une session programmée ne part que si
le coût estimé de son lot tient dans ce qui reste de la fenêtre de cinq
heures, la marge du rangement comprise, et jamais sur une semaine
au-delà de 75 %. Rien ne le vérifie : chez chess, une session a
programmé la suivante « la minute qui suit », sans estimation écrite,
et celle-ci a fini son lot au seuil du rangement (B-0389@99ae998d).
Aucun coût de lot n'y était mesuré : le skill `socle-batch` fait noter
celui de chaque sous-agent, pas celui du lot. Théo veut le résultat,
pas une règle de plus : « éviter de lancer une session alors
qu'objectivement on a pas assez de credits pour faire le travail dans la
session de 5h » (D-0245@49b68464). Le moteur ne connaît ni agent ni
plateforme : il ne lit pas l'utilisation des fenêtres, que seuls les
outils de la plateforme donnent ; l'agent la lui passe, en chiffres.
La spécification est celle de T-0232@88670832 ; cette décision fixe le
format des champs nouveaux.

## Décision

1. *L'utilisation d'une fenêtre, en arguments.* `--usage <cinq
   heures>,<semaine>` : deux pourcentages, de 0 à 100, entiers ou
   décimaux à point, dans cet ordre ; `--usage unknown` le dit sans
   chiffre. Pour la passation, chacun porte sa remise à zéro : `--usage
   <cinq heures>@<remise à zéro>,<semaine>@<remise à zéro>`, la remise à
   zéro en secondes depuis 1970 ou en heure ISO 8601, en UTC.
2. *Sur la ligne de métadonnées d'une entrée du backlog.* `socle start
   <ID>` passe une entrée du backlog ni close ni déjà en cours au statut
   `en cours` ; avec `--usage`, il écrit le champ `utilisation-début`
   (`usage-start`). `socle close <ID>` écrit de même
   `utilisation-fin` (`usage-end`). La valeur : `26 %, 40 %` (en
   anglais, `26%, 40%`), les cinq heures puis la semaine, ou `inconnue`
   (`unknown`). Les deux commandes l'exigent d'un lot, et l'acceptent de
   toute autre entrée. `socle close` d'un lot imprime son coût, pour
   l'entrée du journal de la clôture.
3. *Le coût d'un lot*, fenêtre par fenêtre : son utilisation à la fin
   moins celle du début. Une fenêtre inconnue à l'un des deux bouts, ou
   dont l'écart est négatif (remise à zéro pendant le lot), ne compte
   pas.
4. *L'estimation* du prochain lot, fenêtre par fenêtre : le plus grand
   coût des trois lots clos les plus récents, par numéro, dont cette
   fenêtre compte. `--cost <cinq heures>,<semaine>` la remplace. Sans
   l'une ni l'autre pour une fenêtre, la passation programmée est
   refusée.
5. *Le départ.* `socle handoff write --scheduled` exige `--usage`. Il
   part la minute qui suit l'heure `écrite`, arrondie à la minute
   au-dessus, si l'utilisation plus le coût tient sous 90 % pour les
   cinq heures (la marge du rangement, dix points) et sous 75 % pour la
   semaine, bornes comprises. Sinon, à la remise à zéro de la fenêtre qui
   bloque plus cinq minutes, où cette fenêtre compte zéro, et l'autre est
   rejugée à cette heure : une remise à zéro passée à l'heure jugée met
   sa fenêtre à zéro. Un coût qui dépasse 90 points pour les cinq heures,
   ou 75 pour la semaine, ne tient dans aucune fenêtre entière : refusé,
   le lot se découpe. L'heure de départ n'est jamais dans le passé.
6. *Dans `memory/handoff.md`*, une seconde ligne `>` sous l'estampille,
   pour la passation programmée seule : `départ` (`departure`, heure ISO
   en UTC), `utilisation` (`usage`, `68 % @ <remise à zéro>, 40 % @
   <remise à zéro>`) et `coût` (`cost`, `25 % (L-NNNN), 6 % (L-NNNN)`, le
   lot qui donne chaque estimation, ou `(--cost)`). L'estampille ne
   change pas ; un `départ` illisible est une faute de forme. `socle
   handoff check` imprime l'heure de départ et ses chiffres ; passée à
   l'heure où il tourne, il donne la minute qui suit. Le skill
   `socle-handoff` fait de l'heure imprimée le `run_once_at`.

## Conséquences

Une session programmée ne part plus sur une fenêtre qui ne couvre pas
son lot : la commande recule l'heure elle-même, et la passation dit sur
quels chiffres. Le premier lot après la mise à jour n'a pas de mesure :
`--cost` la donne, puis `socle start` et `socle close` mesurent chaque
lot. L'estimation suit les trois derniers lots : un lot exceptionnel
pèse trois lots, puis s'oublie. Une passation sans `--scheduled` ne
change pas. Se défait en retirant `--usage` et `--cost` de `socle
handoff write` : les champs écrits restent lisibles, sans effet.
