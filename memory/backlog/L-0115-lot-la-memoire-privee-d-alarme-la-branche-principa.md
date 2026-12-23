<!-- socle: couche=backlog zone=publique -->
# L-0115 — Lot — la mémoire privée d'Alarme : la branche principale du dépôt privé à l'agent, et la conversion d'une mémoire existante

> statut : en cours · origine : J-2026-12-23-E · après : T-0370, T-0371 · lu : backlog@b4ecf845 · utilisation-début : 36 % @ 2026-12-23T12:40:00Z, 17 % @ 2026-12-27T20:00:00Z

Ce qui manque encore à Alarme pour rendre sa mémoire privée (D-0355), une fois L-0114
publié : l'agent pousse seul la branche principale du dépôt privé (D-0358), et une
commande convertit la mémoire qui existe (D-0359). Les deux touchent la mémoire privée
(`engine/socle/private.py`) et son skill : une seule relecture les juge. Le lot se
publie dès qu'il est prêt (D-0353).

## Revues

### Passe 1 — 2026-12-23

Commits : e68ecdcb..966cf085
