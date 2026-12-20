<!-- socle: couche=backlog zone=publique -->
# B-0467 — Une chaîne de sessions programmées atteint sans prévenir la profondeur de lignée que la plateforme borne : la dernière ne peut ni reprendre après une limite ni passer la main

> statut : fait · origine : J-2026-12-19-J · lu : backlog@380ac451 · ref : T-0315, ADR-0146

Le constat 21 de chess (`docs/fabrication/chess/retours-2026-12-19.md`),
vu en usage réel du 16 au 17 décembre. Chaque session que crée
`create_session` est un cran de plus dans la lignée de la plateforme,
que `get_session` donne (`lineage` : `depth`, `limit`, 8 ce jour-là
chez chess comme ici). À `depth` 8 sur 8, la plateforme refuse
`create_session`, `create_trigger` et `send_later` (« cannot start
sessions, or create, fire or re-arm routines and reminders ») : la
session ne peut ni reprendre seule après une limite d'usage (skill
`socle-resume`) ni passer la main (skill `socle-handoff`). La garde lui
avait pourtant imprimé deux « Réveils de reprise » à armer, et rien ne
l'avait dit à l'humain une session plus tôt.

Vérifié : ni le moteur ni les skills ne lisent `lineage`. La borne de
la chaîne (`BORNE_DE_LA_CHAINE`, deux lots sans message de l'humain,
`engine/socle/handoff.py`) ne la remplace pas : un message de l'humain
remet la chaîne à 0, pas la lignée, et une passation avant une attente
crée une session de plus ; chez chess, une génération en douze vagues,
une session par vague, atteint la borne de la plateforme en quelques
vagues. Une session que l'humain ouvre lui-même repart à 0 (celle-ci :
`depth` 0).

Chess propose que la garde ou `handoff write --scheduled` lise la
profondeur, prévienne l'humain une session à l'avance qu'il devra
lancer lui-même la suivante, et qu'à la borne la garde n'imprime pas de
réveils. La forme (une borne de plus de `socle-handoff`, qui fait
passer au prompt à copier la session dont la suivante serait à la
borne ; une option de `handoff write` qui la juge, comme les deux
bornes qu'elle refuse déjà) se tranche dans le lot qui le prend, par
une ADR : réversible et mesurable.

## Satisfait quand

- [x] Une passation qui programmerait une session à la profondeur maximale de la plateforme le dit à l'humain, avec ce qu'il devra faire pour la suite, avant que la chaîne s'y arrête (T-0315, ADR-0146)
- [x] Une session à la profondeur maximale ne se fait pas armer de réveils qu'elle ne peut pas armer (T-0315 : aucune ne se programme à cette profondeur)
