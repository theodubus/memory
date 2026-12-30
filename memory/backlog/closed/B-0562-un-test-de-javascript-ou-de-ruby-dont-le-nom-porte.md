<!-- socle: couche=backlog zone=publique -->
# B-0562 — Un test de JavaScript ou de Ruby dont le nom porte une apostrophe se lit coupé : deux tests se confondent, et une raison de désactivation passe pour absente

> statut : fait · origine : J-2026-12-30-A · lu : backlog@118634db · ref : J-2026-12-30-B

Vu dans turtle_survival sous la 0.7.0 (issue 249, turtle_survival-B-0055) : `test("en mode nuit, l'étoile brille", …)` se nomme « en mode nuit, l » ; un second test qui commence pareil
porte le même nom, et l'ajouter avertit que le premier a changé de valeur attendue. En français, l'apostrophe est dans presque tous les noms.

Rejoué ici sur la 0.7.3 : le motif de `engine/socle/adapters/javascript.toml` arrête le nom au premier guillemet venu, simple, double ou accent grave, au lieu de celui qui a ouvert la chaîne ;
celui de Ruby aussi. Le même motif lit la raison d'un test désactivé : `test.skip("l'étoile brille — raison : …")` est refusé comme désactivé sans raison écrite.

Plus grave, vu en écrivant le test : deux tests ainsi confondus, l'un ajouté et la valeur attendue de l'autre changée dans le même commit, et `tests.attendus` ne refusait rien.

## Modèle de menace

Aucun garde-fou nouveau : `tests.attendus` et `tests.creux` gardent leurs règles, et lisent mieux ce qu'ils jugent. Ils arrêtent une valeur attendue changée, un test supprimé ou désactivé
sans raison, sous le nom entier du test. Ils laissent passer ce qu'ils laissaient déjà : un nom calculé (`test.each`, `${…}`) ou écrit sur une autre ligne que `test(`, lu comme avant.

## Satisfait quand

- [x] deux tests dont les noms ne diffèrent qu'après une apostrophe se lisent comme deux tests
- [x] la raison écrite d'un test désactivé se lit, apostrophe ou non
