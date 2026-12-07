<!-- socle: couche=backlog zone=publique -->
# L-0072 — Lot — le journal et la garde : la marge d'une entrée remplie, la citation d'une consigne rangée, la voie sans pull request ouverte

> statut : fait · origine : J-2026-12-07-J · lu : backlog@3cd3e88f · après : T-0244, T-0251, T-0271 · utilisation-début : 9 % @ 2026-12-07T18:30:00Z, 12 % @ 2026-12-14T02:00:00Z · ref : ce commit · utilisation-fin : 46 % @ 2026-12-07T18:30:00Z, 17 % @ 2026-12-14T02:00:00Z

Trois corrections de JA-0006, sur la mémoire qu'écrit le socle et la
garde de la reprise : `socle new journal` garde la marge d'une entrée
remplie (T-0244, `engine/socle/cli.py`) ; `docs.copie` ignore les
lignes citées d'une consigne rangée au journal (T-0251,
`engine/socle/checks_docs.py`, un contrôle qui change : revue
adversariale, modèle de menace d'ADR-0112) ; la garde dit la voie sans
pull request ouverte sur la branche d'une autre session (T-0271,
`engine/socle/handoff.py`, le gabarit de `socle-handoff`).

## Revues

### Passe 1 — 2026-12-07

Commits : 811baa1d..8a3be31a

- Ouvre : rien
