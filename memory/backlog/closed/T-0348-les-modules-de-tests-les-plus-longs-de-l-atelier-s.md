<!-- socle: couche=backlog zone=publique -->
# T-0348 — Les modules de tests les plus longs de l'atelier se mettent de côté pendant les étapes rapides, jusqu'à tenir sous 300 secondes

> statut : fait · origine : D-0348@a31853c2 · besoin : B-0498 · lu : backlog@57dac2c7 · ref : ce commit

Mesurer chaque module sous `SOCLE_RAPIDE`, puis mettre de côté les plus
longs, chacun par lui-même avec sa raison écrite, comme en novembre. La revue
nomme `test_cloture`, `test_demarrage`, `test_notes_de_version`,
`test_regression` et `test_etapes_rapides`, à vérifier. Aucun test ne se
supprime, et aucune valeur attendue ne change.

Écrit autrement (J-2026-12-22-Z) : les trois quarts de la durée de ces
modules étaient l'audit final de l'installeur, relancé dans la mise en place
de chaque test. `depots_modeles.installer` s'en passe ; l'étape tient sous le
seuil sans mettre un seul module de plus de côté, et les six déjà écartés par
ce lot sont revenus dans la vérification rapide.

## Fait quand

- [x] l'étape des tests de `verify --fast` tient sous 300 secondes, mesurée seule sur la machine, le relevé au journal
- [x] aucun module de plus n'est mis de côté : la liste que tient `test_parallele` est celle de novembre, et la CI joue toute la suite
