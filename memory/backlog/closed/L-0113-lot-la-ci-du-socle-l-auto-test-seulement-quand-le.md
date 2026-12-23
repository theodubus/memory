<!-- socle: couche=backlog zone=publique -->
# L-0113 — Lot — la CI du socle : l'auto-test seulement quand le moteur change, et les exécutions dépassées annulées ; la 0.3.2

> statut : fait · origine : J-2026-12-22-AX · après : T-0363, T-0364 · lu : backlog@0e098833 · utilisation-début : 63 % @ 2026-12-23T02:40:00Z, 75 % @ 2026-12-28T02:00:00Z · ref : ce commit · utilisation-fin : 72 % @ 2026-12-23T02:40:00Z, 76 % @ 2026-12-28T02:00:00Z

Les deux tâches de B-0508 : l'une change `engine/socle/cli.py`, l'autre le
gabarit du workflow de la CI, dont la première change l'en-tête. Une seule
relecture les juge. La 0.3.2 se publie à sa clôture, avec les corrections de
L-0112. La copie protégée du workflow de ce dépôt suit son gabarit par une
demande à Théo, qui ne retient pas la publication.

## Revues

### Passe 1 — 2026-12-22

Commits : bdc46bb2..120eea89
- Bloquant : deux tests du lot échouaient dans la CI de l'atelier, qui pose `SOCLE_AUTOTEST_ENSUITE` autour de la suite ; corrigé, leur environnement la retire
- Ouvre : rien
