<!-- socle: couche=demandes zone=publique -->
# D-0257 — Les tests test_le_skill_socle_batch_colle_le_format_compact_au_recap_de_la_cloture et test_les_skills_font_coller_le_compact_dans_un_bloc_de_code_hors_des_deux_lignes_du_recap suivent la phrase de socle-batch qui nomme roadmap --format markdown et sa sortie entière

> date : 2026-11-29 · forme : séance

## Question posée

Question 2, un test à changer. Dans tests/test_suite_du_projet.py, le test test_le_skill_socle_batch_colle_le_format_compact_au_recap_de_la_cloture exige que le skill socle-batch dise « le récap de la clôture colle la sortie de `socle roadmap` », et qu'il ne contienne pas `--format markdown`. Il date de l'époque où la clôture d'un lot collait un format court. Je propose que ce test attende la phrase « colle, dans son bloc de code, la sortie entière de `socle roadmap --format markdown`, lancée au moment de la donner, sans en résumer ni en récrire une ligne », sans plus interdire `--format markdown`. L'autre test, test_les_skills_font_coller_le_compact_dans_un_bloc_de_code_hors_des_deux_lignes_du_recap, suivrait la même phrase. Si tu réponds oui, je fais la phrase et je clos T-0240. Si tu réponds non, le skill garde sa phrase actuelle.

Les tests, leurs valeurs avant et après :
- test_le_skill_socle_batch_colle_le_format_compact_au_recap_de_la_cloture : avant, « le récap de la clôture colle la sortie de `python3 .socle/socle roadmap` » (en : « the closing recap pastes the output of `python3 .socle/socle roadmap` ») et assertNotIn("--format markdown") ; après, « le récap de la clôture colle, dans son bloc de code, la sortie entière de `python3 .socle/socle roadmap --format markdown`, lancée au moment de la donner, sans en résumer ni en récrire une ligne. » (en : « the closing recap pastes, in its code block, the whole output of `python3 .socle/socle roadmap --format markdown`, run when giving it, without summing up or rewriting a line of it. »), sans assertNotIn.
- test_les_skills_font_coller_le_compact_dans_un_bloc_de_code_hors_des_deux_lignes_du_recap : avant, « colle la sortie de `python3 .socle/socle roadmap` dans un bloc de code » (en : « pastes the output of `python3 .socle/socle roadmap` in a code block ») ; après, la même phrase que le précédent, sans « le récap de la clôture ».
