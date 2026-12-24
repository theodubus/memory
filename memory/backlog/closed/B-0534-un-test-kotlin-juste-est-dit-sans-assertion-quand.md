<!-- socle: couche=backlog zone=publique -->
# B-0534 — Un test Kotlin juste est dit sans assertion quand une chaîne brute de plusieurs lignes porte une accolade

> statut : fait · origine : J-2026-12-24-AC · lu : backlog@022c8b3d · ref : D-0381

Vu deux fois chez JustCook, et rejoué ici sur le lecteur de la 0.5.0 (issue 218, JustCook-B-0091). Le corps d'une fonction se
lit ligne par ligne, chaque ligne sans ses chaînes ; une chaîne entre guillemets triples, dont la première accolade est sur la
ligne qui l'ouvre, y perd son accolade ouvrante et garde la fermante, trois lignes plus bas. Le corps finit là, avant
l'assertion : `tests.creux` refuse un test juste, et l'agent sort la chaîne du test pour contenter le contrôle. Une chaîne brute
de Rust (`r#"…"#`) se lit de la même façon, et se trompe de même.

## Modèle de menace

`tests.creux` arrête un test qui passe sans rien mesurer. Ce qui le trompait est la lecture du corps, pas la règle : elle ne
change pas. Le corps lu doit rester celui de la fonction : pris trop court, un test juste est refusé ; pris trop long, un test
creux passe sur l'assertion de son voisin. Un guillemet mal apparié ne doit donc pas retourner la lecture du reste du fichier :
une chaîne qui couvrirait l'en-tête d'une fonction n'en est pas une. Ce qui passe encore, lu comme avant : une chaîne ordinaire
de plusieurs lignes, dans un langage qui l'admet ; et une chaîne longue dont une accolade reste ouverte, dans une fonction
écrite en expression.

## Satisfait quand

- [x] Un test qui affirme après une chaîne de plusieurs lignes n'est pas dit creux, que les accolades de la chaîne s'ouvrent et se
  ferment sur la même ligne ou non
- [x] Un test creux qui porte une telle chaîne reste refusé, même suivi d'un test qui affirme
