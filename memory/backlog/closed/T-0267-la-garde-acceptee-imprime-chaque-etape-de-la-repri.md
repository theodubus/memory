<!-- socle: couche=backlog zone=publique -->
# T-0267 — La garde acceptée imprime chaque étape de la reprise, prune-branches et la pull request compris

> statut : fait · origine : J-2026-12-05-D · besoin : B-0402 · lu : backlog@a3551626 · après : D-0269 · ref : ce commit

`socle handoff check`, acceptée (`cmd_handoff`, `engine/socle/cli.py`),
imprime chaque étape qui reste à la session neuve, dans l'ordre : se
placer sur la référence ; la pull request (sur la branche de travail, la
pull request ouverte de cette branche devient la sienne ; sur la branche
d'une autre session, la voie de T-0266) ; le premier commit qui retire la
passation, poussé aussitôt ; `python3 .socle/socle prune-branches` ; la
chaîne ; l'alerte de retard quand la tête locale est en retard sur la
passation ; les remises à zéro des deux fenêtres que porte la passation,
encore à venir, pour les réveils de reprise. Avec sa note de version,
française et anglaise.

Avant son lot, une demande : toute étape de plus change la valeur
attendue de `test_la_commande_ecrit_la_passation_puis_la_trouve_et_juge_sa_garde`
(`tests/test_passation.py`), dont un `assertEqual` fige les quatre lignes
de la garde acceptée ; le sous-agent de L-0068 l'a arrêtée là. À
trancher dans la même conception : une session locale encore sur la
branche par défaut n'est pas sur la branche d'une autre session, et peut
se placer sur celle de la passation.

## Fait quand

- [x] Un test de la garde acceptée voit chaque étape, sur la branche de travail et sur celle d'une autre session
- [x] Un test voit une remise à zéro passée tue, et une à venir imprimée
