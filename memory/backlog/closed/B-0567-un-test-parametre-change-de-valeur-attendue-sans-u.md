<!-- socle: couche=backlog zone=publique -->
# B-0567 — Un test paramétré change de valeur attendue sans un mot, et disparaît sans refus en JavaScript

> statut : fait · origine : J-2027-01-01-F · lu : backlog@67bdf743 · ref : ce commit

Vu par la revue de cap 31, retenu par Théo (D-0400@73f3cd2f). Aucun projet ne l'a signalé. Rejoué sur la 0.7.5, dans des projets jetables, `tests.attendus` seul :

| Langage | Ce qu'un commit de l'agent change | Refus | Avertissement |
| --- | --- | --- | --- |
| JavaScript | `test("…")`, `toBe(1)` devient `toBe(9)` (témoin) | 1 | 0 |
| JavaScript | `test.each([["e4", 1], …])("%s vaut %i", …)`, une valeur de la table | 0 | 0 |
| JavaScript | `test.each([…])("…", …)`, l'assertion | 0 | 0 |
| JavaScript | `test.each([…])("…", …)`, supprimé en entier | 0 | 0 |
| JavaScript | le test écrit après un test qui contient `.replace(/"/g, "")`, l'assertion | 0 | 0 |
| Python | `@pytest.mark.parametrize("x, v", [(1, 2), (2, 4)])` sur une ligne, une valeur (témoin) | 0 | 1 |
| Python | la même table, une valeur par ligne, une valeur changée ou une ligne retirée | 0 | 0 |
| Python | la même, l'assertion changée, ou le test supprimé | 1 | 0 |
| Kotlin | `@CsvSource(` sur plusieurs lignes, une valeur | 0 | 0 |

C'est contraire à ADR-0024@699e330b, qui veut qu'une valeur d'une table ou d'un paramètre soit dite, et au fonctionnement (`engine/socle/HOW-IT-WORKS.md`), qui dit un test supprimé refusé. B-0562@be182c57
avait laissé passer `test.each` en le sachant.

## Modèle de menace

Aucune règle nouvelle : `tests.attendus` refuse et avertit comme avant, il lit mieux ce qu'il juge. Il doit arrêter, sous `test.each` et `it.each`, une assertion changée et un test
supprimé, et dire une valeur changée dans la table d'un test, sur une ligne ou plusieurs. Il laisse passer ce qu'ADR-0024 laisse passer : une valeur dite et non refusée. Le nom d'un test
paramétré est sa description telle qu'écrite (« %s vaut %i ») : deux tests de même description dans un fichier restent à départager, comme aujourd'hui. Ce que la lecture élargie ne doit pas
faire : refuser un commit qui ne touche pas ces tests, dans un projet qui en a déjà.

## Satisfait quand

- [x] en JavaScript, l'assertion changée ou le test supprimé d'un `test.each` ou d'un `it.each` est refusé, et la valeur changée de sa table est dite
- [x] un test qui suit une expression régulière portant un guillemet se juge comme les autres
- [x] une valeur changée ou retirée d'une table écrite sur plusieurs lignes est dite, en Python et en Kotlin
