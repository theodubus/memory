<!-- socle: couche=backlog zone=publique -->
# B-0417 — Le coût d'un lot qui court sur plusieurs fenêtres de cinq heures se calcule comme s'il n'en avait qu'une, et fausse le journal et l'estimation du départ

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : L-0069

Le retour 2 de chess (J-2026-12-05-A), vu sur deux lots de chess (« +57 points,
9 % → 66 % », et « +26 points » pour environ 50 réels), menés sur plusieurs sessions et fenêtres. `socle start` et
`socle close --usage` ne prennent que l'utilisation des deux fenêtres,
sans leur remise à zéro : le coût est la différence, et seul un écart
négatif trahit un changement de fenêtre (`cout_mesure`,
`engine/socle/handoff.py`). Ce coût faux entre au journal et dans
l'estimation de l'heure de départ d'une passation programmée.

## Satisfait quand

- [x] Un lot dont le début et la fin ne tombent pas dans la même fenêtre de cinq heures n'a pas de coût chiffré dans ce qu'impriment la clôture et la passation
