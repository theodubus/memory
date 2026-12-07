<!-- socle: couche=backlog zone=publique -->
# B-0407 — verify --fast ne juge pas la plage que le push enverra : memoire.lectures y passe, puis le pre-push le refuse

> statut : fait · origine : J-2026-11-30-D · lu : backlog@7f13615b · ref : B-0372, ADR-0104, ce commit

Chez chess, le 30 novembre : `socle verify --fast` passait, et le hook
avant push a refusé le même arbre sur `memoire.lectures`, une consigne de chess
citée sans empreinte dans sa passation et son journal. L'échec se voit au push, après le commit, au lieu d'avant.

La cause, lue dans le code (non reproduite sur l'arbre de chess) : les
deux ne jugent pas la même plage.

- `verify --fast` (`cmd_verify`, `engine/socle/cli.py`) juge l'arbre
  contre la base de travail, le point de divergence avec la branche par
  défaut (`base_de_travail`, `engine/socle/utils.py`).
- Le hook avant push (`git_pre_push`, `engine/socle/hooks.py`) juge en
  plus, pour les contrôles qui comparent à une base, la plage qui part :
  du commit distant de la branche au commit local (`plage_poussee`),
  celle que jugera la CI du push.
- Depuis B-0372, `memoire.lectures` laisse citer sans empreinte une
  consigne née dans la plage jugée. Une consigne écrite sur la branche
  et déjà poussée est née depuis la base de travail, pas depuis le
  dernier push : la vérification rapide l'exempte, le hook avant push
  non.

Le défaut n'est pas propre à `memoire.lectures` : tout contrôle à base
dont le verdict dépend de la plage peut diverger de même (la docstring
de `plage_poussee` le dit des dispenses et des validations plus
anciennes de la branche). Le refus avant push reste juste ; c'est la
vérification rapide qui ne le prédit pas.

Vu une seconde fois le même jour, dans l'atelier (J-2026-11-30-F) : le
hook avant push a refusé `memoire.ajout-seul` et `docs.correspondance`
sur la plage qui part, que `verify --fast` laissait passer.

À trancher dans sa spécification : où juger aussi la plage depuis le
dernier push (la vérification rapide, le hook avant commit, le contrôle
de fin de tour), et ce que ce second jugement coûte en temps.

## Satisfait quand

- [x] Un arbre que le hook avant push refuse sur un contrôle qui compare à une base, `socle verify --fast` le refuse aussi, sur la même branche poussée
- [x] Le refus se voit avant le commit qui le porte, pas seulement au push
