<!-- socle: couche=backlog zone=publique -->
# B-0537 — L'installeur avertit que des tests Kotlin seraient sautés quand la racine de Gradle définit test et testClasses pour tous les modules

> statut : fait · origine : J-2026-12-24-AC · lu : backlog@022c8b3d · ref : D-0381

Vu chez JustCook à trois mises à jour, en 0.3.0, 0.3.3 et 0.5.0 (issue 219, JustCook-B-0094). Le projet garde les commandes JVM de
l'adaptateur Kotlin, et définit `test` et `testClasses` à la racine de son build, qui dépendent des tâches de chaque module : tous
ses tests tournent. L'installeur ne lit que les commandes et les greffons, avertit que des tests seraient sautés, et demande une
décision à l'humain dont le projet n'a pas besoin.

## Satisfait quand

- [x] Un projet dont la racine définit les tâches que ses commandes lancent ne reçoit plus l'avertissement
- [x] Un projet dont les tests seraient sautés le reçoit toujours, et il y lit cette issue
