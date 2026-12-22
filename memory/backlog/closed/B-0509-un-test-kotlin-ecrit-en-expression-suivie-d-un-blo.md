<!-- socle: couche=backlog zone=publique -->
# B-0509 — Un test Kotlin écrit en expression suivie d'un bloc est lu jusqu'à sa première ligne vide seulement : le contrôle des tests creux le dit sans assertion

> statut : fait · origine : J-2026-12-22-AO · lu : backlog@5d77ef5d · ref : ce commit

Vu chez JustCook, relevé dans son compte rendu du 22 décembre
(`docs/fabrication/justcook/mise-a-jour-2026-12-22-soir.md`) et rejoué ici : le corps de
`fun un() = runTest { … }` s'arrête à sa première ligne vide. L'assertion
placée après n'est pas vue, et `tests.creux` refuse le test comme s'il ne
mesurait rien. Le même corps écrit sans ligne vide, ou en `{ … }` sans `=`,
est lu en entier. `runTest` est la forme ordinaire d'un test de coroutine :
l'agent doit retirer ses lignes vides pour passer.

## Satisfait quand

- [x] Un test Kotlin valide, écrit en expression suivie d'un bloc qui a des lignes vides, passe le contrôle des tests creux
