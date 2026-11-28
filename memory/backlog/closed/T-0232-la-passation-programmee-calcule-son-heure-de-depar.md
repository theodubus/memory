<!-- socle: couche=backlog zone=publique -->
# T-0232 — La passation programmée calcule son heure de départ sur l'utilisation des fenêtres et le coût mesuré des lots

> statut : fait · origine : J-2026-11-28-G · besoin : B-0389 · ref : D-0245, ce commit · lu : backlog@502e7c7c

Un commit, avec son ADR (le format des champs nouveaux). Le moteur ne
lit pas l'utilisation des fenêtres : l'agent la lui passe, telle que la
plateforme la donne (`rate_limit_info` : `utilization`, `resetsAt`). Le
moteur garantit le résultat que Théo demande (D-0245) : il calcule
l'heure, l'agent la recopie.

## Spécification

- **Le coût d'un lot se mesure.** `socle start <ID>` passe une entrée
  ouverte du backlog `en cours` ; pour un lot, il exige `--usage
  <cinq heures>,<semaine>` (en %) et l'écrit sur sa ligne de
  métadonnées. `socle close L-NNNN` exige de même `--usage`, l'écrit,
  et imprime le coût du lot (l'écart, fenêtre par fenêtre) pour l'entrée
  du journal de la clôture. `--usage unknown` le dit explicitement, sans
  chiffre. Une fenêtre remise à zéro pendant le lot (écart négatif) ne
  compte pas.
- **L'estimation.** Le coût du prochain lot, fenêtre par fenêtre : le plus
  grand écart des trois derniers lots clos mesurés ; `--cost
  <cinq heures>,<semaine>` le remplace ; sans mesure ni `--cost`, la
  passation programmée est refusée, et le dit.
- **Le départ.** `socle handoff write --scheduled` exige `--usage
  <cinq heures>@<remise à zéro>,<semaine>@<remise à zéro>` (secondes
  depuis 1970, ou heure ISO en UTC). Il part la minute qui suit si
  l'utilisation plus le coût tient sous 90 % pour les cinq heures (la
  marge du rangement, dix points) et sous 75 % pour la semaine ; sinon à
  la remise à zéro de la fenêtre qui bloque, plus cinq minutes, la fenêtre
  à zéro rejugée (la semaine peut encore bloquer). Un lot qui ne tient
  dans aucune fenêtre entière est refusé : le découper. La passation
  écrit son heure de départ et ses chiffres ; `socle handoff check` les
  imprime, et le skill `socle-handoff` fait du départ le `run_once_at`.
- Les gabarits `socle-handoff` et `socle-batch` le disent ; `FORMAT.md`,
  l'aide, les notes de version française et anglaise.

## Fait quand

- [x] `socle handoff write --scheduled` sans `--usage`, ou sans mesure ni `--cost`, est refusé ; un défaut injecté et un témoin sain dans `engine/socle/selftest.py`
- [x] sur des chiffres qui ne tiennent pas, la passation part à la remise à zéro de la fenêtre qui bloque plus cinq minutes, et dit sur quels chiffres ; sinon la minute qui suit ; des tests le montrent
- [x] `socle start` et `socle close` d'un lot inscrivent l'utilisation de chaque fenêtre, et la clôture imprime le coût du lot
