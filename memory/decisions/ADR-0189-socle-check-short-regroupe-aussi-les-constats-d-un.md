<!-- socle: couche=decisions zone=publique -->
# ADR-0189 — socle check --short regroupe aussi les constats d'une même cause : l'audit de l'installeur (amende ADR-0077)

> statut : acceptée · date : 2026-12-24 · source : B-0528@f8f442d9, T-0396@824a5498, ADR-0077@1b7b9292 · lu : decisions@b066d33a

## Contexte

Le point 3 d'ADR-0077@1b7b9292 réserve la ligne commune à la fin de tour. L'installeur lance `socle check --short` pour son
audit, et imprimait donc une ligne par fichier protégé, au-dessus des étapes que l'agent doit suivre (B-0528@f8f442d9).

## Décision

`socle check --short` imprime aussi la ligne commune à la place des constats qui en portent une. Le reste du point 3 ne change
pas : sans `--short`, `socle check` les liste un par un, et la ligne commune dit par quelle commande ; un fichier que la mise à
jour n'a pas posé garde sa ligne.

Écarté : ne regrouper que dans l'installeur. Personne d'autre ne lance `--short` dans le moteur, et qui le demande veut du bref.

## Conséquences

La sortie de l'installeur, sur une mise à jour rejouée de la 0.3.0, passe de 25 469 à 10 107 octets. Se défait d'un argument
dans `cmd_check`.
