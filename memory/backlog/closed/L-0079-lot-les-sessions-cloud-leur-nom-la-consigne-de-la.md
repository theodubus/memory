<!-- socle: couche=backlog zone=publique -->
# L-0079 — Lot — les sessions cloud : leur nom, la consigne de la session créée, « Ensuite », l'archivage de la chaîne

> statut : fait · origine : J-2026-12-14-S · lu : backlog@07bfc71c · après : T-0289, T-0290, T-0291, T-0292 · utilisation-début : 14 % @ 2026-12-15T00:30:00Z, 26 % @ 2026-12-21T02:00:00Z · ref : ce commit · utilisation-fin : 58 % @ 2026-12-15T00:30:00Z, 32 % @ 2026-12-21T02:00:00Z

Le lot des sessions cloud dans JA-0006, les gênes que Théo a nommées
chez chess (B-0441, B-0442) et deux défauts de la passation programmée
(B-0443, B-0444). Toutes touchent la garde de la passation
(`engine/socle/handoff.py`, `engine/socle/templates/handoff-steps.md`)
ou le skill `socle-handoff` : le nom de la session, calculé par une
commande neuve (T-0289, `socle-resume`) ;
la consigne de ne pas rendre compte (T-0290) ; la façon d'arrêter, sous
« Ensuite » (T-0291) ; l'archivage de la chaîne, une étape de la reprise
(T-0292).

## Revues

### Passe 1 — 2026-12-14

Commits : f5fa2755..596d8b23
- Bloquant : le nom perdait le lot clos au tour même qui le livre
- Bloquant : l'archivage de la chaîne ne gardait pas une session au travail non poussé, que son conteneur perdrait
- Ouvre : rien
