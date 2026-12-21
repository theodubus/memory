<!-- socle: couche=demandes zone=publique -->
# D-0335 — Trois valeurs attendues de tests/test_skills.py changent pour le skill socle-direction-review

> date : 2026-12-21 · forme : séance

## Question posée

Trois valeurs attendues de `tests/test_skills.py` à changer. T-0325 ajoute au produit un skill nouveau, `socle-direction-review` (la revue de cap). L'installeur pose tous les skills de son dossier, donc trois tests qui listent ou comptent les skills du produit changent mécaniquement, d'un nom ajouté :

1. `test_l_installeur_les_pose_et_la_politique_les_protege`, la liste des skills du produit : avant `socle-batch, socle-handoff, socle-private-memory, socle-request, socle-resume, socle-review, socle-update` ; après `socle-batch, socle-direction-review, socle-handoff, socle-private-memory, socle-request, socle-resume, socle-review, socle-update`.
2. `test_dans_les_deux_langues_ils_passent_leurs_controles`, la ligne de l'installeur : avant `skills du socle posés dans .claude/skills : socle-batch, socle-handoff, socle-private-memory, socle-request, socle-resume, socle-review, socle-update` ; après la même ligne, avec `socle-direction-review` après `socle-batch`.
3. `test_chaque_skill_du_produit_laisse_sa_marge_sous_son_plafond`, le nombre de skills du produit : 7 devient 8.

Oui : ces trois valeurs changent dans le lot. Non : la revue de cap n'a pas de skill à elle et va dans un skill existant.
