<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

Les retours de chess et de turtle_survival du 14 décembre sont triés
(J-2026-12-14-A) : neuf besoins, B-0437 à B-0445, dans JA-0006. Le
premier lot, L-0077, est clos (J-2026-12-14-H) : la garde de passation,
le push de mémoire seule, les branches, les liens ; `MOTEUR_DE_CHESS`
avancé à `c8afadbe` (B-0368). Sa pull request se fusionne CI verte ; la
session passe la main, la fenêtre de cinq heures à 80 %.

## Prochaines étapes

1. Le lot de l'installeur : B-0434 (la commande qui donne les lignes de
   la demande des fichiers protégés ; l'étape de « Et maintenant » en
   sous-points) et B-0435 (la dernière note de la copie ; la règle du
   prompt dans `delegate-lot`). Leurs tâches restent à écrire.
2. Le lot de la fin de tour et des sessions cloud : B-0438 (la langue du
   dernier message), B-0439 (le changement de session sur un tour qui
   reprend un lot ; la taille du contexte à la fin de tour), B-0441
   (l'archivage), B-0442 (le nom des sessions), B-0443 (« Pour toi »),
   B-0444 (le compte rendu à la créatrice). Leurs tâches restent à
   écrire ; `hooks.py` (fin de tour) et les gabarits de `socle-handoff`,
   `socle-resume`, `socle-batch`.
3. Puis une seule mise à jour des deux pilotes, et le relevé d'une
   séance ordinaire de chess, le second critère de JA-0006.
4. Ensuite : B-0101, JA-0003 (B-0391), B-0104, B-0158, B-0188, B-0369.
