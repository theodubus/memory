<!-- socle: couche=backlog zone=publique -->
# L-0089 — Lot — deux retours de chess que Théo a validés : la feuille de route sans coupure, l'archivage de la chaîne d'avant

> statut : fait · origine : J-2026-12-20-B · après : T-0318, T-0317 · lu : backlog@ab83f0fa · utilisation-début : 65 % @ 2026-12-20T03:10:00Z, 74 % @ 2026-12-20T20:00:00Z · ref : ce commit · utilisation-fin : 16 % @ 2026-12-20T08:10:00Z, 80 % @ 2026-12-20T20:00:00Z

Deux retours de chess du 19 décembre, au jalon JA-0006, que Théo a
relevés lui-même et dont il a validé les valeurs attendues : la feuille
de route au format `markdown` sans retour à la ligne au milieu d'une
entrée (T-0318, B-0470, D-0312), dans `engine/socle/roadmap.py` et
`tests/test_suite_du_projet.py` ; l'archivage, à une reprise que l'humain
demande, des sessions finies de la chaîne qui a écrit la passation
(T-0317, B-0469, D-0313), dans `engine/socle/handoff.py`,
`engine/socle/sessions.py`, le gabarit des étapes de la reprise et
`tests/test_passation.py`. Chacune a son ADR et sa note de version.

## Revues

### Passe 1 — 2026-12-20

Commits : af4053a5..8489b3f2
- Ouvre : rien
