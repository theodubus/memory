<!-- socle: couche=backlog zone=publique -->
# L-0075 — Lot — tests.attendus sans la documentation d'un test, et socle consumption qui dit ses zéros

> statut : fait · origine : J-2026-12-07-AI · lu : backlog@6f2716c9 · après : T-0277, T-0246 · utilisation-début : 2 % @ 2026-12-08T01:50:00Z, 9 % @ 2026-12-14T14:00:00Z · ref : J-2026-12-07-AN · utilisation-fin : 32 % @ 2026-12-08T01:50:00Z, 13 % @ 2026-12-14T14:00:00Z

Deux petites corrections du moteur, que chess reçoit, chacune avec sa
note de version : `tests.attendus` ne compte plus la documentation qui
ouvre le corps d'un test parmi ses valeurs changées hors des assertions
(T-0277, `engine/socle/checks_tests.py`, son modèle de menace dans
B-0430) ; `socle consumption` imprime ses lignes de refus à zéro et sa
table des fenêtres closes, « aucune » quand elle est vide (T-0246,
`engine/socle/consumption.py`). Leurs tests, la note de version et le
prompt de mise à jour de chess.

## Revues

### Passe 1 — 2026-12-07

Commits : 3bbe0f79..7ef17a3f

- Bloquant : le critère de B-0404, chaque mesure de socle consumption zéro compris, ne tenait que pour les refus et les fenêtres closes
