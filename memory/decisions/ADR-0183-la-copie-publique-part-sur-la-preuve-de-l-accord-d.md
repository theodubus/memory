<!-- socle: couche=decisions zone=publique -->
# ADR-0183 — La copie publique part sur la preuve de l'accord de l'humain, pas sur l'absence d'un refus (amende ADR-0181)

> statut : acceptée · date : 2026-12-23 · source : ADR-0181@b3454be7, ADR-0179@ae75f14a, B-0518@84a09bc2 · lu : decisions@ff3f649e

## Contexte

ADR-0181@b3454be7 (point 2) retient la copie quand un contrôle échoue : une politique changée sans
validation, une liste de termes raccourcie. La revue du lot a trouvé six chemins par lesquels une
liste élargie, que personne n'avait validée, partait quand même, parce que `protege.fichiers`
n'échouait pas : une base mal devinée quand la branche par défaut n'est ni `main` ni `master`,
une installation en cours, aucun ancêtre commun, un contrôle en panne, l'adoption, un changement
déjà fusionné. Elle a aussi trouvé des fichiers que la relecture ne lisait pas sans le dire, et des
CI dites vertes sans qu'un test ait tourné. Un fichier publié ne se reprend pas.

## Décision

1. **La copie ne part que si une demande validée cite la politique telle qu'elle est**, son chemin
   et son empreinte. Cela se lit au dernier commit, sans base. Le refus donne la ligne à écrire dans la
   demande.
2. **Un terme privé que la branche par défaut a porté, et que la liste n'a plus**, attend de même
   une demande validée. Un terme ajouté puis repris dans sa branche reste libre (ADR-0179@ae75f14a).
3. **L'envoi rejoue lui-même**, sans l'adoption, le périmètre, les fuites et l'empreinte du moteur.
4. **Ce que la relecture ne sait pas lire est une fuite** : un nom hors de l'UTF-8, un contenu que
   git ne rend pas. Du moteur, ne part et n'est dispensé de relecture que ce que son empreinte
   couvre. Un texte se lit dans le codage que dit sa marque ; un binaire part sans que ses termes
   privés soient cherchés, et le guide le dit.
5. **Tout test qu'un adaptateur désigne part**, ou la copie est refusée : aucune CI ne le lancerait
   plus. Dans la copie, une étape de tests qui n'en trouve aucun, quand le projet en a, est un échec.
6. **De plusieurs exécutions d'un commit, la pire compte** ; une exécution annulée n'est ni verte ni rouge.

Écartés : corriger les six chemins un à un, le septième restant à trouver ; retenir la copie sur
tout contrôle rouge, qui ôterait à l'agent le verdict de ses tests ; laisser un test de côté sur un
avertissement, que personne ne lit dans une CI verte.

## Conséquences

Une installation qui déclare une copie d'emblée attend aussi l'accord, que l'installation ne demandait
pas. Un projet garde ses demandes validées, même anciennes : celle qui approuve la politique
en place doit rester lisible. Revenir à une ancienne liste déjà validée n'est retenu que par
`protege.fichiers`, sur la branche qui le fait. Se défait dans `ce_qui_retient` de
`engine/socle/public_copy.py`.
