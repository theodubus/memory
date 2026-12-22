<!-- socle: couche=backlog zone=publique -->
# B-0498 — La vérification avant push de l'atelier est repassée au-delà de son seuil de 300 secondes

> statut : fait · origine : J-2026-12-22-O · ref : D-0348@a31853c2, B-0382@1ab440c1, D-0237@a8741331, ce commit · lu : backlog@57dac2c7 · réserve : propre à l'atelier, hors de JA-0006 ; à mener au lot qui suit L-0107 · trié : L-0107

La suggestion 3 de la revue de cap 24, que Théo retient. Chaque push de code
de l'atelier attend sa suite de tests rapide : 173 secondes à la clôture de
B-0382, 321,7 le 21 décembre, 305 pour les tests seuls le 22. Les modules mis
de côté en novembre le restent ; d'autres ont grossi depuis. La CI joue
toujours la suite entière.

## Satisfait quand

- [x] la vérification rapide de l'atelier tient sous son seuil de 300 secondes, seule sur la machine
- [x] la CI joue toujours la suite entière
