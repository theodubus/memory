<!-- socle: couche=backlog zone=publique -->
# T-0348 — Les modules de tests les plus longs de l'atelier se mettent de côté pendant les étapes rapides, jusqu'à tenir sous 300 secondes

> statut : ouvert · origine : D-0348@a31853c2 · besoin : B-0498 · lu : backlog@57dac2c7

Mesurer chaque module sous `SOCLE_RAPIDE`, puis mettre de côté les plus
longs, chacun par lui-même avec sa raison écrite, comme en novembre. La revue
nomme `test_cloture`, `test_demarrage`, `test_notes_de_version`,
`test_regression` et `test_etapes_rapides`, à vérifier. Aucun test ne se
supprime, et aucune valeur attendue ne change.

## Fait quand

- [ ] l'étape des tests de `verify --fast` tient sous 300 secondes, mesurée seule sur la machine, le relevé au journal
- [ ] le test qui tient la liste des modules mis de côté nomme les nouveaux, et la CI les joue
