<!-- socle: couche=backlog zone=publique -->
# B-0530 — Une apostrophe dans un commentaire fait disparaître le code entre deux docstrings : une fonction testée passe pour sans test

> statut : fait · origine : J-2026-12-24-S · lu : backlog@83221dcb · ref : D-0381

Vu chez Alarme en 0.3.3 (`docs/fabrication/alarme/mise-a-jour-2026-12-24.md`, défaut 1), rejoué ici. `sans_commentaires`
(`engine/socle/tests_reader.py`) retire d'abord les commentaires de bloc, docstrings comprises, en sautant les chaînes mais pas
les commentaires de fin de ligne : l'apostrophe de « d'erreurs » y ouvre une chaîne, que ferme celle de la docstring suivante,
et ce qui va jusqu'à la docstring d'après est retiré comme un commentaire. `tests.code-teste` refuse alors une fonction testée,
et l'agent n'a d'issue qu'une dispense fausse. À l'inverse, une docstring gardée à tort fait passer pour testée la fonction
qu'elle cite. En français, une apostrophe de commentaire est le cas ordinaire.

## Modèle de menace

`tests.code-teste` arrête une fonction publique qu'aucun test ne nomme. Ce qui le trompait est la lecture des commentaires, pas
la règle : elle ne change pas. Une fonction citée dans un commentaire ou une docstring ne compte toujours pas pour testée. Ce qui
passe encore : une fonction nommée dans le code d'un test sans y être éprouvée, et un adaptateur propre à un projet qui déclare
des blocs sans déclarer ses commentaires de fin de ligne, lu comme avant.

## Satisfait quand

- [x] Une fonction qu'un test appelle est vue testée, quels que soient les commentaires et les docstrings autour de l'appel
- [x] Une fonction citée seulement dans un commentaire ou une docstring reste sans test
