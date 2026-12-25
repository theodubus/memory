<!-- socle: couche=backlog zone=publique -->
# T-0410 — Quatre tests attendent au moins les noms connus, et refusent toujours un retrait

> statut : fait · origine : J-2026-12-24-AF · besoin : B-0540 · ref : D-0384, ce commit · lu : backlog@3fcfcbbe

Un commit, ces quatre changements validés par Théo (D-0384@0d3b010b) : la question d'avant ne nommait pas les tests, et
`tests.attendus` exige une décision qui les nomme. Avant, puis après :

- `test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres` (`tests/test_passation.py`) : la liste exacte des quatorze
  étapes ; les quatorze, dans cet ordre, d'autres admises entre elles.
- `test_l_installeur_les_pose_et_la_politique_les_protege` (`tests/test_skills.py`) : la liste exacte des sept skills ; les sept au
  moins.
- `test_dans_les_deux_langues_ils_passent_leurs_controles` (`tests/test_skills.py`) : la ligne de l'installeur avec les sept noms ; la
  ligne avec tous les skills du gabarit.
- `test_chaque_skill_du_produit_laisse_sa_marge_sous_son_plafond` (`tests/test_skills.py`) : 7 skills ; 7 au moins.

## Fait quand

- [x] Théo a validé les quatre changements, sa réponse consignée
- [x] Un nom ajouté passe les quatre tests ; un nom retiré, ou deux étapes échangées, en fait échouer un, essayé à la main
