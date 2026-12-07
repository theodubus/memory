<!-- socle: couche=backlog zone=publique -->
# B-0429 — L'AGENTS.md de ce dépôt n'a plus la section du socle de son gabarit depuis le 26 novembre : sa règle de reprise charge encore socle-handoff

> statut : fait · origine : J-2026-12-07-U · lu : backlog@0778d979 · ref : J-2026-12-07-AF

Vu à la vérification de la revue de cap 16 (J-2026-12-07-Q) : la
section du socle de l'`AGENTS.md` de ce dépôt n'a pas suivi son gabarit
(`engine/socle/templates/AGENTS.md`) depuis T-0206, le 26 novembre
(e64aa56b). L'installeur, relancé en mode amont pour les copies des
skills, la remettait à son état commité, parce qu'elle dépassait alors
le budget du fichier (J-2026-11-13) ; posée aujourd'hui, elle fait
15 364 octets pour 16 000. Cette session a démarré sur sa règle de
reprise d'avant ADR-0131, qui fait charger `socle-handoff`.

## Satisfait quand

- [x] La section du socle de l'`AGENTS.md` de ce dépôt est celle que pose son gabarit
