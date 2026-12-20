<!-- socle: couche=demandes zone=publique -->
# D-0313 — Le test test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres attend l'étape chaine-d-avant, après chaine, pour l'archivage de la chaîne d'avant (T-0317)

> date : 2026-12-20 · forme : séance

## Question posée

Question 4, posée par la session d'avant à la clôture de L-0088, le 19 décembre. Valides-tu une valeur attendue, pour l'archivage de la chaîne d'avant à une reprise que tu demandes (T-0317) ? La garde imprimerait une étape de plus, `chaine-d-avant`, quand le commit de la passation nomme sa session. Le test `test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres` (`tests/test_passation.py`) fige la liste des étapes :
- avant : `…, "chaine", "renommer", "reveils"` ;
- après : `…, "chaine", "chaine-d-avant", "renommer", "reveils"`.
- Oui : je le fais ; non : ces sessions restent à archiver à la main.
