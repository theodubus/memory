<!-- socle: couche=backlog zone=publique -->
# T-0407 — Les tâches de test définies à la racine de Gradle font taire l'avertissement, qui dit cette issue

> statut : fait · origine : J-2026-12-24-AC · besoin : B-0537 · lu : backlog@022c8b3d · ref : ce commit

`modules_hors_jvm` lit les tâches que le build de la racine enregistre lui-même : `test` fait taire l'avertissement des tests,
`testClasses` celui de la compilation, chacun le sien. La section « Kotlin » de la spécification des adaptateurs dit cette issue.

## Fait quand

- [x] Avec `test` et `testClasses` définies à la racine, en Kotlin comme en Groovy, plus d'avertissement ; il paraissait avant
- [x] Avec `test` seule sous Android, une définition en commentaire, ou dans un module, l'avertissement reste
- [x] Le message et la spécification nomment cette issue
