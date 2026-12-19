<!-- socle: couche=backlog zone=publique -->
# T-0318 — Le format markdown de la feuille de route ne passe plus à la ligne ; le rendu du terminal garde sa largeur

> statut : ouvert · origine : J-2026-12-19-J · besoin : B-0470 · lu : backlog@01482dd6

Un commit, sur la réponse de Théo à la question qui nomme le test
dont la valeur attendue change (`test_le_bloc_de_code_porte_le_texte_du_terminal`,
`tests/test_suite_du_projet.py`, qui affirme que le bloc porte le texte
du terminal, coupé à 48 caractères) : le format `markdown` ne passe plus
à la ligne, une entrée sur sa ligne, ses retraits gardés ; le rendu du
terminal garde `LARGEUR`. Le contrôle de la feuille de route recopiée
juge la sortie nouvelle. Une ADR, après D-0228 ; une note de version.

## Fait quand

- [ ] Un test voit une entrée plus longue que `LARGEUR` tenir sur une seule ligne du format `markdown`, et passer à la ligne dans le rendu du terminal
- [ ] Un test voit la fin de tour accepter la feuille de route nouvelle collée telle quelle
