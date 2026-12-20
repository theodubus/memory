<!-- socle: couche=backlog zone=publique -->
# B-0478 — La fin de tour prend pour une feuille de route recopiée un message qui cite un compte d'avancement et un identifiant sur une même ligne, comme une liste de tests à valider

> statut : ouvert · origine : commit:32c800d9 · ref : B-0392, ADR-0151@ca898639, L-0091 · lu : backlog@76668b61 · réserve : constat de revue qui ne bloque pas et ne casse pas un projet réel ; jusqu'aux relevés d'après la mise à jour des pilotes (D-0284) · trié : L-0091

Vu en usage réel le 20 décembre, noté au chantier actif au commit
32c800d9 : la question à Théo qui nommait les tests de T-0322 avec leur
valeur avant et après citait, dans une liste numérotée, une valeur
attendue comme « 2. [0/1] L'entrée JA-0002 (JA-0002) » ; la fin de tour
l'a prise pour la feuille de route recopiée sous une autre forme
(`roadmap.recopie`, B-0392) et a relancé le tour.

La revue de L-0091 l'a vérifié : ce n'est pas une régression du lot.
Une ligne qui porte un compte d'avancement et un identifiant du backlog
était déjà refusée avant lui ; le lot étend la règle aux lignes en
retrait qui prolongent le compte (ADR-0151@ca898639), ce qui la fait
tirer aussi sur « - Tests : [3/4] passent » suivi, en retrait, d'une
ligne qui cite un besoin. Le même message reviendra : la question qui
nomme les tests d'une valeur attendue changée en a la forme. Une piste
de la revue : ne juger qu'une ligne qui commence comme une étape (un
rang, puis le compte), hors des guillemets « » et du code en ligne.

## Satisfait quand

- [ ] Un message qui cite, entre guillemets ou en code, une ligne de la feuille de route avec son compte et son identifiant n'est pas pris pour la feuille recopiée
- [ ] La feuille de route recopiée sous une autre forme reste refusée
