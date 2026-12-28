<!-- socle: couche=backlog zone=publique -->
# T-0423 — Le rappel de session-title running dit la session d'avant quand une passation attend, au lieu de se taire

> statut : fait · origine : J-2026-12-28-D · besoin : B-0550 · lu : backlog@507e081d · ref : ce commit

Quand une passation attend, le rappel nomme la session qui l'a écrite (`nommee_par`) et dit les trois cas : la session la reprend, ses étapes
suffisent ; elle ne la reprend pas mais part de sa branche, elle archive cette session aux conditions de la reprise ; sinon, elle la laisse,
et le récap le dit à l'humain avec son lien. Une fois par session, comme aujourd'hui.

## La voie choisie (28 décembre)

Au premier tour, la session ne sait pas encore si elle reprendra la passation, et deux tests affirment que `running` se tait quand une
passation attend (`test_la_session_qui_reprend_une_passation_ne_la_recoit_pas`,
`test_une_passation_fusionnee_dont_la_reference_locale_est_perimee_attend`). Le rappel vient donc à la fin du tour, quand la session se
renomme sous un autre statut (`scheduled`, `yours`, `done`) : aucun test ne change, et le moteur sait lequel des trois cas dire.

- Rien si la session a retiré la passation depuis son départ, ou si c'est elle qui l'a écrite sans en remplacer une autre.
- La passation d'une autre session, que la tête locale contient, ou que cette session a réécrite : l'archiver aux conditions de la reprise.
- La passation d'une autre session, que la tête locale ne contient pas : la laisser, et la dire à l'humain avec son lien.

Le code : `archivage_sans_passation`, `connues`, `_ecrite_par` et `caduque` (`engine/socle/handoff.py`), `du_commit` et `depart_de_la_session`
(`engine/socle/sessions.py`), `cmd_session_title` (`engine/socle/cli.py`). La marque « une fois par session » a son propre fichier.

## Fait quand

- [x] un test lit le rappel et la session nommée, dans chacun des deux cas et dans les deux langues, et son silence au second appel
- [x] aucun test existant ne change de valeur attendue
- [x] les cas où il se tait aujourd'hui pour une autre raison (hors du cloud, passation retirée par cette session) se taisent encore
