<!-- socle: couche=demandes zone=publique -->
# D-0299 — Les trois valeurs attendues de tests/test_skills.py qui listent ou comptent les skills posés gagnent socle-update : valider ou refuser ?

> date : 2026-12-15 · forme : séance

## Question posée

Réponds `valider` ou `refuser` sur les trois valeurs attendues de `tests/test_skills.py` qui changent avec le nouveau skill `socle-update` (celui qui mène la mise à jour quand tu dis « mets à jour le socle »). Dans chaque cas, seul le nom du nouveau skill s'ajoute, et les tests restent aussi stricts :
1. Dans `test_l_installeur_les_pose_et_la_politique_les_protege`, `"socle-update"` s'ajoute à la fin de la liste des skills posés : `["socle-batch", "socle-handoff", "socle-private-memory", "socle-request", "socle-resume", "socle-review"]` devient `["socle-batch", "socle-handoff", "socle-private-memory", "socle-request", "socle-resume", "socle-review", "socle-update"]`.
2. Dans `test_dans_les_deux_langues_ils_passent_leurs_controles`, `, socle-update` s'ajoute à la fin de la ligne « skills du socle posés… » : `skills du socle posés dans .claude/skills : socle-batch, socle-handoff, socle-private-memory, socle-request, socle-resume, socle-review` devient `skills du socle posés dans .claude/skills : socle-batch, socle-handoff, socle-private-memory, socle-request, socle-resume, socle-review, socle-update`.
3. Dans `test_chaque_skill_du_produit_laisse_sa_marge_sous_son_plafond`, le nombre de skills attendu passe de 6 à 7.

Avec `valider`, le lot L-0083 se livre. Avec `refuser`, le skill n'entre pas dans le produit et les pilotes gardent leurs longs prompts.
