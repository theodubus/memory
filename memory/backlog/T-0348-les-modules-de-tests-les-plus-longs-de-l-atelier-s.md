<!-- socle: couche=backlog zone=publique -->
# T-0348 — Les modules de tests les plus longs de l'atelier se mettent de côté pendant les étapes rapides, jusqu'à tenir sous 300 secondes

> statut : en cours · origine : D-0348@a31853c2 · besoin : B-0498 · lu : backlog@57dac2c7

Mesurer chaque module sous `SOCLE_RAPIDE`, puis mettre de côté les plus
longs, chacun par lui-même avec sa raison écrite, comme en novembre. La revue
nomme `test_cloture`, `test_demarrage`, `test_notes_de_version`,
`test_regression` et `test_etapes_rapides`, à vérifier. Aucun test ne se
supprime, et aucune valeur attendue ne change.

Mis de côté le 22 décembre (J-2026-12-22-Y) : `test_cloture`,
`test_reponse_avant_le_lot`, `test_regression`, `test_etapes_rapides`, et
une seule classe de `test_demarrage` et de `test_notes_de_version`. L'étape
est passée de 305 à 272 secondes : sous le seuil, avec peu de marge. Reste à
écarter aussi `test_renommages` et `test_initialisation` (49 s chacun), puis
à mesurer sans rien d'autre sur la machine.

## Fait quand

- [ ] l'étape des tests de `verify --fast` tient sous 300 secondes, mesurée seule sur la machine, le relevé au journal
- [ ] le test qui tient la liste des modules mis de côté nomme les nouveaux, et la CI les joue
