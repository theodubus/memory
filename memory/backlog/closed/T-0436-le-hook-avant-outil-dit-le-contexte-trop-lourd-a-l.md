<!-- socle: couche=backlog zone=publique -->
# T-0436 — Le hook avant outil dit le contexte trop lourd à l'agent, au commit, une fois par palier, hors de la sortie de la commande

> statut : fait · origine : J-2026-12-30-A · besoin : B-0561 · lu : backlog@118634db · ref : J-2026-12-30-A

`engine/socle/hooks.py`, selon la spécification de B-0561 ; la preuve d'usage qu'ADR-0098@3081a5ed demande y est. Une décision complète ADR-0186.

## Fait quand

- [x] au-delà du seuil, un `git commit` reçoit le rappel par `additionalContext`, et le commit suivant ne le reçoit plus avant 125 000 jetons de plus
- [x] une autre commande, l'appel d'un sous-agent et une session sous le seuil ne reçoivent rien
- [x] le hook avant commit se tait quand le hook avant outil l'a dit au même palier, et le dit sinon
