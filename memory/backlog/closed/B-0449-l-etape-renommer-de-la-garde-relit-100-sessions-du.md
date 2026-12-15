<!-- socle: couche=backlog zone=publique -->
# B-0449 — L'étape renommer de la garde relit 100 sessions du compte, environ 18 600 jetons par reprise pour quelques-unes utiles : son limit passe à 10

> statut : fait · origine : J-2026-12-15-O · ref : D-0296@eed21f34, J-2026-12-15-R · lu : backlog@24495af8

L'étape `renommer` de la garde d'une reprise (ADR-0141, ADR-0142) fait
lister les sessions du compte par `list_sessions` (`mine`, `limit` 100).
À la reprise du 15 décembre, l'appel rend environ 38 Ko pour 73
sessions, dont 4 seulement portent « · memory · », aux rangs 0 à 3 : le
contexte prend 18 608 jetons, relus ensuite à chaque appel de la
session (revue de cap 19, J-2026-12-15-N). Les sessions passées au
prompt à copier ne s'archivent pas : la liste grossit d'une session par
lot, jusqu'à 100.

Théo retient la suggestion avec 10 (D-0296) : le `limit` de l'étape
passe à 10, dans les deux langues du gabarit des étapes, avant la mise à
jour unique des pilotes, qui la reçoivent avec la note `2026-12-15-d`.
Une session finie au-delà du dixième rang garde son signe : Théo
l'accepte.

## Satisfait quand

- [x] À la reprise d'une passation, l'étape `renommer` fait lister au plus 10 sessions du compte, dans les deux langues, et les pilotes la reçoivent dans leur mise à jour
