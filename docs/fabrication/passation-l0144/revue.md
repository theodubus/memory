# La passation de L-0144 : deux correctifs relus, cinq bloquants à corriger

Ce dossier se retire à l'intégration du lot. Il porte le travail fait, pas encore
poussé comme du code, parce qu'un bloquant se corrige avant le push.

## Reprendre le travail

```sh
git am -3 docs/fabrication/passation-l0144/0001-tests-parametres.patch
git am -3 docs/fabrication/passation-l0144/0002-version-0.8.0.patch
```

- **Un seul commit par commande** : les deux `git am` se lancent à part.
- **Un conflit attendu, au seul journal**, à chacun des deux : garder les deux côtés, les
  entrées dans l'ordre H, I, J.
- **Le premier correctif** porte T-0443 et T-0444, leurs tests, deux défauts injectés, un
  témoin et les notes de version ; le second, T-0445, sa décision et la 0.8.0. Chacun ferme ses
  tâches. Le message du premier commence par « fix: » : ses tests échouent avec l'ancienne
  lecture, ce qui a été vérifié.
- Corriger les bloquants dans ces commits ou à leur suite, avant le push. Les tests du lot
  une fois poussés, une valeur attendue n'y change plus sans validation.

## Les cinq bloquants

Le relecteur, Opus 5.6, a joué chaque cas sur le moteur d'avant et sur celui du lot. Ses
scripts sont dans `cas-de-la-revue.txt` : `h.py` est le banc, dont le chemin `ROOT` est à
adapter à deux copies du dépôt, `old` et `new`. Les numéros de ligne sont ceux du lot appliqué.

1. **Le motif `strings` de JavaScript avale du JSX** (`engine/socle/adapters/javascript.toml`,
   ligne 99 ; cas `c3`, `c5`). Dans `rendu={(x) => <Item nom={x} />}`, l'accolade suivie
   d'une espace puis de `/>` ouvre une « expression régulière » jusqu'au prochain `/` de la
   ligne : une accolade disparaît, et le corps du test finit trop tôt ou trop tard. Un test
   simple que le commit ne touche pas est refusé, et un test sans assertion passe. Piste
   essayée par le relecteur, bonne sur ses cinq lignes : `(?![*/>])` au lieu de `(?![*/])`.
2. **Un test simple renommé ou déplacé avec son annotation est refusé comme supprimé**
   (`engine/socle/checks_tests.py`, `parametres`, lignes 364 et 431 à 434 ; cas `c3`, `c6`,
   `c9`). « Déplacé tel quel » compare maintenant les valeurs de tous les attributs :
   `@DisplayName("…")` changé avec le nom, `@Timeout(5)` ajouté, un gabarit de `test.each`
   réindenté, un cas ajouté à un test paramétré renommé. Rien de cela n'était refusé avant.
3. **Un test paramétré supprimé passe encore** quand sa table est une constante et qu'un autre
   a le même corps (mêmes lignes ; cas `c4`) : `parametres` ne voit pas le nom de la
   constante. Piste du relecteur pour 2 et 3 : n'accepter comme destination d'un déplacement
   qu'un test absent de la base, `f.fichier in changes and (f.fichier, f.nom) not in
   groupes_avant`. Elle donne le bon verdict sur tous ses cas. Sa limite : supprimer le
   doublon exact d'un test simple serait refusé, ce qui passait avant ; à juger.
   `tests.test_attendus` n'a pas été rejoué en entier avec elle.
4. **Un type TypeScript sur plusieurs lignes cache encore le test** (`table`, ligne 89 du même
   adaptateur, et `_apres_la_table` dans `engine/socle/tests_reader.py` ; cas `c10`) :
   `it.each<{`, un champ par ligne, puis `}>([`, la forme de prettier. De même un type qui
   contient une parenthèse, `test.each<[string, () => number]>([`. Le type est à sauter par le
   lecteur, comme la table, et non par le motif d'une ligne.
5. **Une assertion écrite dans la table ne compte pas** (`affirme`, dans le même lecteur ; cas
   `c4`) : `["vide", [], (r) => expect(r).toBe(0)]`, puis `verifier(somme(entree));`. La CI
   refuse alors un test sain que le commit ne touche pas. Piste : chercher aussi l'assertion
   dans `f.table`, ses chaînes ôtées comme le fait `attribut_nu`.

Chaque correction a son test, qui échoue sur le lot tel qu'il est dans les correctifs.

## Ce que la revue écarte

Jamais vu en usage réel, ou déjà ainsi avant le lot : la table de `describe.each`, qui ne se
compare pas ; `test.concurrent.only.each` ; un gabarit dont un cas ajouté avertit ;
`it.each(CAS)("%s", verifie)`, refusé comme l'est `it("x", verifie)` ; un `textBlock` de Java
dont une ligne ressemble à une méthode ; une clé d'adoption qui change de libellé. Le coût de
lecture est bon : 1 500 tests paramétrés en moins d'une seconde.

Vérifié sans constat sur du code réel : 349 fichiers JavaScript, 28 tests de plus lus et aucun
perdu ; 1 787 fichiers Python, aucune fonction perdue et aucun refus neuf.

## Ensuite

La passe s'écrit dans L-0144, section `## Revues`, avec une ligne par bloquant et « Ouvre : rien ».
La correction des points 2 et 3 touche la règle du déplacement : si elle dépasse quelques lignes, une
seconde passe la relit, elle seule. Puis le push, la pull request, qui dit `Closes #256`, la CI, la
fusion, et la distribution de la 0.8.0.
