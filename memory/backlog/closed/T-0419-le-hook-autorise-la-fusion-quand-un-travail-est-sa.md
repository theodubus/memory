<!-- socle: couche=backlog zone=publique -->
# T-0419 — Le hook autorise la fusion quand un travail est sauté par sa condition, accepte l'ordre inverse des deux champs, et dit à l'agent pourquoi il se tait

> statut : fait · origine : J-2026-12-28-A · besoin : B-0544 · après : D-0387 · lu : backlog@8a978cb4 · ref : ce commit

chess-B-0170 (issue 231) : `controles_reussis` tient un travail sauté pour un échec. Un workflow lancé sur `push` et sur `pull_request`, dont un
travail est réservé à l'un des deux, en laisse un sauté sur chaque commit : le hook n'autorise alors jamais la fusion.

Sous D-0387 validée :

- un travail ou une suite « skipped » ne retient plus l'accord, si au moins un travail est réussi ; « neutral », annulé, en échec ou en
  cours le retiennent toujours. Un travail sauté parce qu'un autre a échoué reste arrêté par cet échec ;
- `-f merge_method=…` avant `-f sha=…` vaut la forme du guide : la commande reste comparée en entier ;
- quand la commande est la bonne et que GitHub la retient, le hook dit à l'agent lequel des contrôles, ou quelle lecture, l'a fait taire,
  sans rien décider : Claude Code juge comme sans lui. La raison va aussi à la trace.

Une ADR amende ADR-0199@b6067a7d ; le modèle de menace de B-0544 et la note de version suivent. Claude Code peut refuser que l'agent écrive ce code
(J-2026-12-26-F) : l'appel revient alors à Théo, sans autre voie.

**D-0387 est validée** (J-2026-12-28-F). Claude Code a refusé cette écriture le 28 décembre (J-2026-12-28-G). **Théo l'autorise**, le même jour
(D-0390, J-2026-12-28-L), dans la conversation de la session d'avant. Si Claude Code la refuse encore, aucune autre voie : demander à Théo de le
confirmer dans la conversation de la session qui l'écrit.

## Fait quand

- [x] un test par cas : sauté avec un réussi, tous sautés, sauté avec un échec, « neutral », l'ordre inverse, chacun avec son témoin
- [x] un test lit la raison du silence, et qu'elle n'autorise ni ne refuse rien
- [x] rejoué sur la forme du workflow de l'issue, le hook autorise
