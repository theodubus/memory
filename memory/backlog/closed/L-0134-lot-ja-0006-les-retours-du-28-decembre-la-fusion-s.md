<!-- socle: couche=backlog zone=publique -->
# L-0134 — Lot JA-0006 — les retours du 28 décembre : la fusion sur une CI à travaux sautés, la mise à jour qui se voit, un défaut reçu jamais redemandé

> statut : fait · origine : J-2026-12-28-B · après : T-0420, T-0421, T-0423 · lu : backlog@e24fd2f9 · utilisation-début : 19 % @ 2026-12-28T14:00:00Z, 2 % @ 2027-01-04T02:00:00Z · ref : ce commit · utilisation-fin : 46 % @ 2026-12-28T14:00:00Z, 6 % @ 2027-01-04T02:00:00Z

Les retours de chess et de turtle_survival sur la 0.6.0 (issues 231, 233, 234 et 235), et le rythme de la revue de cap (B-0551). Ils touchent la fin de tour, le hook avant outil et ce que
l'état dit à l'humain. T-0419 et T-0424, qui attendent Théo, sont passées à L-0135 :
le lot se livre sans elles. Le lot change le
hook : revue adversariale, qui vérifie que rien ne casse (ADR-0098@3081a5ed). Une version suivra T-0419, dont le défaut arrête chess.

## Revues

### Passe 1 — 2026-12-28

Commits : d3c0fbd7..52c9056b
- Bloquant : la session qui a déjà poussé sa propre passation n'apprenait rien de celle qui attend ailleurs
- Ouvre : rien
