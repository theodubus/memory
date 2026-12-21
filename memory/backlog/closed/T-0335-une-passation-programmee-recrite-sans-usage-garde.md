<!-- socle: couche=backlog zone=publique -->
# T-0335 — Une passation programmée récrite sans --usage garde son départ et ses chiffres tant que son départ est à venir, sur la même branche

> statut : fait · origine : J-2026-12-21-AG · besoin : B-0485 · lu : backlog@837280e2 · ref : ce commit

Un commit. `socle handoff write --scheduled` sans `--usage`, `--cost` ni
`--start`, sur une passation programmée de la même branche dont le départ
est encore à venir, garde son départ, ses motifs, son utilisation, son
coût et son plafond (ADR-0120@75fb1504), et ne change que « ce qui
attend », la chaîne et l'heure d'écriture : la tâche programmée, déjà à
cette heure, n'a pas à changer. Départ passé, autre branche, passation
non programmée : refusée comme avant, `--usage` exigé. Le skill
`socle-handoff` le dit à la ligne du commit nécessaire après la
passation. Le choix en décision ; les tests, les messages traduits, la
note de version, française et anglaise.

## Fait quand

- [x] Un test récrit une passation programmée sans `--usage` et y lit le même départ et les mêmes chiffres, « ce qui attend » changé ; départ passé ou autre branche, la récriture sans `--usage` est refusée
