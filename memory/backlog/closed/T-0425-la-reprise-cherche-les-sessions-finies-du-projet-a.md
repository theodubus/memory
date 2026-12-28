<!-- socle: couche=backlog zone=publique -->
# T-0425 — La reprise cherche les sessions finies du projet au-delà des dix dernières du compte

> statut : fait · origine : J-2026-12-28-H · besoin : B-0552 · lu : backlog@25944719 · ref : ce commit

L'étape et le rappel gardent la première page de dix, qu'un test lit (`tests/test_passation.py`, « `limit` 10 »), et ajoutent les suivantes
(`after_id`) jusqu'à une borne : une session plus vieille que quelques jours, à fixer sur le coût d'une page, environ mille caractères par
session le 28 décembre. Aucune valeur attendue ne change alors. À regarder d'abord : si une session finie sans suite programmée pouvait
se dire elle-même à archiver dans la mémoire, ce qui éviterait toute liste longue.

## Fait quand

- [x] un test lit, dans l'étape `renommer` et dans le rappel, en français et en anglais, la suite de la liste au-delà de la première page et sa borne
- [x] la note de version le dit
