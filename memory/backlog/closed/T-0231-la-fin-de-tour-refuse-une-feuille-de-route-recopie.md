<!-- socle: couche=backlog zone=publique -->
# T-0231 — La fin de tour refuse une feuille de route recopiée sous une autre forme, et exige sa sortie après la clôture d'un lot

> statut : fait · origine : J-2026-11-28-G · besoin : B-0392 · ref : D-0246, ADR-0098, ce commit · lu : backlog@502e7c7c

Un commit. La preuve vue en séance qu'ADR-0098 exige pour toucher au hook
de l'agent : la feuille de route que l'agent de chess a donnée à Théo,
recopiée dans D-0246.

## Spécification

- **Une feuille de route recopiée.** Le dernier message, que l'agent ait
  agi ou non, donne les étapes de la feuille de route sous une autre forme
  que sa sortie quand, sans contenir la ligne de titre de cette sortie
  (« La suite de <projet> — », dans la langue du projet) : une de ses
  lignes porte un compte d'avancement (`[1/4]`, `[ 0/2 ]`) avec un
  identifiant du backlog, ou il nomme au moins trois des étapes que
  `socle roadmap` numérote sous « Ensuite » (jalons et lots).
- **Après la clôture d'un lot.** `socle close L-NNNN` laisse une marque
  locale (sous `.socle/trace/`) : la fin de tour suivante exige la ligne de
  titre de la feuille de route dans le dernier message ; la marque tombe
  quand c'est fait, ou après le rappel unique (`stop_hook_active`), comme
  le récap.
- **Le refus dit sa voie**, un appel au plus : coller telle quelle la
  sortie de `python3 .socle/socle roadmap --format markdown`. Il se trace
  (`tracer_refus`) ; refusé pour cela seul, le message qui corrige n'a pas
  à redire le récap, comme pour les liens (B-0371).

## Modèle de menace

L'agent n'est pas un adversaire : il résume par habitude, pour faire
court. Pas couvert : une sortie dont le titre est collé et le reste
réécrit ; un résumé qui ne nomme que deux étapes sans compte
d'avancement. Le risque inverse, un récap qui nomme trois jalons pour une
autre raison, coûte un appel : coller la sortie.

## Fait quand

- [x] un dernier message qui recopie la feuille de route à la manière de l'agent de chess (D-0246) est refusé à la fin du tour, et un test le montre
- [x] après `socle close` d'un lot, un dernier message sans la sortie de `socle roadmap` est refusé une fois, et celui qui la colle passe
- [x] un récap qui ne nomme que le prochain jalon passe ; un défaut injecté et un témoin sain dans `engine/socle/selftest.py`
