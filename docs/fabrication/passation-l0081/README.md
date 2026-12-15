# Passation de L-0081

Les deux commits du lot L-0081, pas encore relus, en correctifs
(J-2026-12-15-I). Ils s'appliquent sans conflit sur le commit qui porte
ce dossier ; l'entrée de journal de T-0296, J-2026-12-15-H, est déjà au
journal, hors d'eux.

1. `0001-…` : T-0296, le nom de la session dès le premier tour, dans
   `socle-resume`, la copie protégée remise par l'installeur en mode
   amont ; T-0296 clos.
2. `0002-…` : T-0295, l'étape `renommer` de la garde de la reprise ; la
   liste des clés de
   `test_les_deux_langues_ont_les_memes_etapes_et_les_memes_parametres`
   change, sous la demande D-0295. T-0295 reste ouvert.

La marche à suivre, dans la session neuve, après les étapes de la garde :

1. Appliquer les correctifs, dans l'ordre : `git am -3` sur les deux
   fichiers `.patch` de ce dossier.
2. Retirer ce dossier dans un commit.
3. D-0295 répondue (skill `socle-request`, « Relayer une réponse ») :
   validée, T-0295 se coche et se clôt, avec son entrée de journal ;
   refusée, la règle se plie dans le texte de l'étape `chaine`, sans clé
   nouvelle, et le test reprend sa liste d'avant.
4. La revue du lot entier, le dossier complet (`socle review`) : le lot
   touche la copie protégée du skill ; l'agent la relit lui-même, moins
   de 150 lignes de code et de tests, ni contrôle, ni refus, ni hook.
5. La livraison selon `delegate-lot` : B-0446 et B-0447 clos avec leurs
   tâches, L-0081 clos avec `--usage`, la pull request, sa CI, la fusion,
   la distribution.
