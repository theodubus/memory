<!-- socle: couche=backlog zone=publique -->
# L-0059 — Lot — le pilotage et le budget de JA-0006 : la feuille de route, le départ de la passation, le tri de la réserve

> statut : fait · origine : J-2026-11-28-G · après : L-0058, T-0231, T-0232, T-0233 · lu : backlog@502e7c7c · ref : ce commit · utilisation-fin : 71 %, 53 %

Le premier des deux lots de JA-0006 que Théo fait mener avant la pause
(D-0247) : les critères du pilotage et du budget de l'état satisfaisant
(D-0249). Ses tâches touchent la fin de tour et la feuille de route
(`engine/socle/hooks.py`, `engine/socle/human.py`), la passation et la
clôture (`engine/socle/handoff.py`, `engine/socle/archive.py`,
`engine/socle/cli.py`, les gabarits `socle-handoff` et `socle-batch`),
l'état de la réserve (`engine/socle/memory.py`, `engine/socle/state.py`),
et `engine/socle/selftest.py`. Il change des contrôles : revue
adversariale.

## Revues

### Passe 1 — 2026-11-28

Commits : 162d6abf..0fb3634e
- Bloquant : l'utilisation que la plateforme donne en fraction (0.89) lue comme des points, d'où une session programmée qui part à 89 % réels
- Ouvre : rien
