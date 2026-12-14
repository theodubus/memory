<!-- socle: couche=backlog zone=publique -->
# L-0078 — Lot — l'installeur : la demande des fichiers protégés, la dernière note d'une copie

> statut : fait · origine : J-2026-12-08-E · lu : backlog@3158898b · après : T-0285, T-0286, T-0287, T-0288 · utilisation-début : 0 % @ 2026-12-14T19:30:00Z, 12 % @ 2026-12-21T02:00:00Z · ref : ce commit · utilisation-fin : 40 % @ 2026-12-14T19:30:00Z, 18 % @ 2026-12-21T02:00:00Z

Le lot de l'installeur dans JA-0006 : ce que la mise à jour d'un pilote
fait faire à la main, ou laisse deviner. La demande qui approuve les
fichiers protégés, pré-remplie par `socle new request --protected`
(T-0285, `engine/socle/cli.py`), et l'étape de « Et maintenant » qui la
dit en session cloud, en sous-points (T-0286,
`engine/socle/installer.py`) ; la dernière note de version de la copie
d'avant, de la nouvelle et de celle en place (T-0287,
`engine/socle/installer.py`, `engine/socle/state.py`) ; la règle du
prompt de mise à jour d'un pilote (T-0288,
`.claude/skills/delegate-lot/SKILL.md`).

## Revues

### Passe 1 — 2026-12-14

Commits : a2275546..6482f411
- Ouvre : rien
