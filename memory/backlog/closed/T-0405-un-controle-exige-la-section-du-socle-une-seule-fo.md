<!-- socle: couche=backlog zone=publique -->
# T-0405 — Un contrôle exige la section du socle une seule fois entre ses deux marqueurs, et l'installeur ne la double jamais

> statut : fait · origine : J-2026-12-24-AC · besoin : B-0535 · lu : backlog@022c8b3d · ref : ce commit

`instructions.source-unique` juge aussi la section du socle du fichier qui fait foi. L'installeur, quand seul le marqueur de début
manque, retrouve la section à son titre et la régénère en place ; dans les autres cas, il n'y touche pas et dit quoi remettre.

## Fait quand

- [x] Le défaut injecté, le marqueur de début retiré, est refusé ; un projet sain, et un dont une phrase cite les marqueurs, passent
- [x] Une branche poussée sans le marqueur, puis réparée par un commit, passe la CI
- [x] L'installeur relancé sans le marqueur de début laisse une seule section, à jour, et le texte du projet intact
- [x] Sans le marqueur de fin, ou avec deux sections, l'installeur ne touche pas au fichier et dit quoi faire
