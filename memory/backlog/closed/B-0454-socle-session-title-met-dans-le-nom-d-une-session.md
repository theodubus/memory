<!-- socle: couche=backlog zone=publique -->
# B-0454 — socle session-title met dans le nom d'une session le lot en cours qu'une autre session mène, sans moyen de nommer une session hors lot

> statut : fait · origine : J-2026-12-16-B · ref : ADR-0138@4d378b48, ce commit · lu : backlog@bc484cfa

Relevé par les deux pilotes à leur mise à jour du 16 décembre
(J-2026-12-16-B) : la session de turtle_survival qui faisait la mise à
jour s'est nommée avec L-0033, le lot en cours qu'une autre session
mène ; celle de chess, avec L-0044, hors de la mise à jour. Le nom
d'une session est ce que Théo lit, parmi ses sessions de plusieurs
dépôts, pour retrouver laquelle est laquelle (ADR-0138) ; il le
trompait ici.

`sessions.lot` prend le lot en cours, sinon le dernier clos depuis le
départ ; `--batch L-NNNN` en nomme un autre, mais rien ne nomme une
session hors lot. Une session qui travaille hors du lot en cours, la
mise à jour du socle d'abord, doit pouvoir se nommer sans lot, et le
skill qui la mène le lui dire.

## Satisfait quand

- [x] Une session hors lot se nomme sans lot par `socle session-title`, et le skill `socle-update` le fait faire, dans les deux langues
