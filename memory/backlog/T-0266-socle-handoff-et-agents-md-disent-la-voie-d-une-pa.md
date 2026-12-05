<!-- socle: couche=backlog zone=publique -->
# T-0266 — socle-handoff et AGENTS.md disent la voie d'une passation portée par la pull request d'une branche où la session ne pousse pas

> statut : ouvert · origine : J-2026-12-05-D · besoin : B-0400 · lu : backlog@a3551626

Le gabarit de `socle-handoff`, français et anglais (« La session neuve »,
« La pull request ouverte »), et la section du socle des gabarits
`AGENTS.md` et `AGENTS.en.md` (« Livrer le travail ») : quand la garde
accepte une passation portée par la branche d'une autre session, où la
session neuve ne pousse pas, la pull request reste celle de la session
d'avant. Si la politique permet à l'agent de fusionner et que l'outil
GitHub de sa session le peut, CI verte sur la tête, la session la fusionne
d'abord, puis relance la garde, qui trouve la passation sur la branche par
défaut. Sinon, elle se place sur cette branche, part la sienne d'elle, y
retire la passation au premier commit, poussé aussitôt, et n'ouvre pas de
pull request tant que l'autre est ouverte : la fusionner revient à
l'humain, que « Pour toi » le lui dise avec son lien ; fusionnée, la
session ouvre la sienne. La fusion par `gh api` reste refusée sur une tête
que ce clone n'a pas poussée (ADR-0126, J-2026-11-30-F). Une décision le
consigne.

## Fait quand

- [ ] Un test du texte du skill et des gabarits affirme les deux voies, en français et en anglais
