<!-- socle: couche=backlog zone=publique -->
# T-0360 — Le corps d'un test Kotlin « = bloc { … } » se lit jusqu'à l'accolade qui le ferme

> statut : fait · origine : J-2026-12-22-AO · besoin : B-0509 · lu : backlog@5d77ef5d · ref : ce commit

La lecture des corps écrits en expression (`expression_body`,
`engine/socle/tests_reader.py`) : quand l'expression ouvre une accolade, le
corps va jusqu'à celle qui la ferme, lignes vides comprises. Une expression
sans accolade se lit comme avant.

## Fait quand

- [x] Un test : `fun un() = runTest { … }`, une ligne vide avant son assertion, est lu en entier et passe
- [x] Un test : le même sans assertion est toujours refusé, et la fonction qui le suit n'est pas prise dans son corps
