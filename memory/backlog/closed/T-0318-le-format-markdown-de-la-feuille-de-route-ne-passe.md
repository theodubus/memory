<!-- socle: couche=backlog zone=publique -->
# T-0318 — Le format markdown de la feuille de route ne passe plus à la ligne ; le rendu du terminal garde sa largeur

> statut : fait · origine : J-2026-12-19-J · besoin : B-0470 · ref : D-0312@fd2fbc61, J-2026-12-20-C · lu : backlog@01482dd6

Un commit, sur la réponse de Théo à la question qui nomme les deux tests
dont la valeur attendue change, dans `tests/test_suite_du_projet.py` :
`test_le_bloc_de_code_porte_le_texte_du_terminal`, qui affirme que le
bloc `markdown` porte le texte du terminal, coupé à 48 caractères, et
porterait ce texte sans coupure ; et
`test_le_prochain_jalon_sans_rien_se_signale_avant_la_tache_prete_hors_du_jalon`,
qui attend dans le bloc la ligne coupée « nothing ready, » et y
trouverait la ligne entière. Essayé le 19 décembre (J-2026-12-19-O) :
`_plier` et `texte` prennent une largeur, `None` pour ne pas couper,
que `markdown` passe ; le rendu du terminal garde `LARGEUR` ; le
contrôle de la feuille recopiée (`porte_la_sortie`) accepte la sortie
coupée comme l'autre ; aucun autre test de ce fichier ne change. Une
ADR, après D-0228 ; une note de version.

## Fait quand

- [x] Un test voit une entrée plus longue que `LARGEUR` tenir sur une seule ligne du format `markdown`, et passer à la ligne dans le rendu du terminal
- [x] Un test voit la fin de tour accepter la feuille de route nouvelle collée telle quelle
