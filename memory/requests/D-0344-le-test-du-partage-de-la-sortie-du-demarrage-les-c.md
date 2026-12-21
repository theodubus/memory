<!-- socle: couche=demandes zone=publique -->
# D-0344 — Le test du partage de la sortie du démarrage : les consignes prennent la place des faits, puis des décisions

> date : 2026-12-21

## Décision demandée

Approuves-tu de changer ce qu'attend le test `test_quand_tout_depasse_chaque_partie_garde_sa_part`, pour qu'il admette que tes consignes prennent, au démarrage, la place des faits puis des décisions ?

## Contexte

**Le projet.** Ce dépôt fabrique le socle, l'outil qui donne à un projet logiciel une mémoire, des contrôles et des règles de travail pour son agent de code ; chess et turtle_survival sont les deux projets réels qui l'emploient.

**Le chantier.** Le 21 décembre, tu as retenu la suggestion de la revue de cap : montrer toutes tes consignes au démarrage, avant les titres des faits, quand la place manque. Le correctif est écrit, et c'est le dernier avant de mettre à jour turtle_survival et chess : dans ce dépôt, le démarrage montre maintenant tes 39 consignes, au lieu de 24 à la dernière reprise.

**La question.** Un test écrit avant cette règle affirme le contraire, et un test existant ne change ce qu'il attend qu'avec ton accord nommé.

Au démarrage d'une session, l'agent reçoit un résumé borné à 9 500 octets, partagé entre cinq parties : l'état du projet, le chantier actif, tes consignes, les titres des faits et ceux des décisions. Le test, dans `tests/test_demarrage.py`, fait déborder les cinq parties à la fois sous une borne plus petite. Avant : chacune des cinq tient dans sa propre part, donc des consignes sont coupées pendant que des faits s'affichent. Après : l'état et le chantier actif tiennent toujours dans leur part ; les consignes prennent plus que la leur, sans dépasser leur part, celle des faits et celle des décisions réunies ; aucun fait ni aucune décision ne s'affiche tant qu'une consigne manque. La borne totale, et la ligne qui dit ce qui est coupé, restent vérifiées comme avant.

## Éléments cités

- D-0342@86d72d96 — ta décision du 21 décembre, qui retient la règle : toutes les consignes au démarrage, avant les titres des faits.
- B-0489@31b58765 — le besoin né de cette décision : aucune consigne ne manque tant qu'un titre de fait ou de décision s'affiche.

## Où regarder

- Le test d'aujourd'hui, avant le changement : https://github.com/theodubus/memory/blob/f1548b687145f890e367396d5890cab8c46c288f/tests/test_demarrage.py#L295

## Options

- Valider : le test suit la règle, et le correctif se fusionne. Effort nul ; risque faible : quand la place manque, moins de titres de faits, puis de décisions, s'affichent au démarrage, et ils se relisent dans leurs fichiers ; réversible.
- Refuser : le test reste, et le correctif ne se fusionne pas : tes consignes les plus récentes continuent d'être coupées. Effort nul ; réversible.

## Conséquences

Si tu valides : l'agent fusionne le correctif, puis te dit de mettre à jour turtle_survival et chess. Si tu refuses : la règle retenue ne s'applique pas, et l'agent te demande s'il faut l'abandonner. Sans réponse : le correctif attend, et ces mises à jour avec lui.

## Recommandation

Valider. Vérifié : avec le correctif, les 39 consignes de ce dépôt s'affichent, avec 7 titres de faits et les 10 dernières décisions ; les 28 tests du démarrage passent avec le test changé, et un test nouveau vérifie la règle sur soixante tailles de consignes. Supposé : que lire ses consignes dès le démarrage fait mieux suivre à l'agent les plus récentes.

## Réponses possibles

- `valider` — la valeur attendue de ce test change, et le correctif est fusionné.
- `refuser` — le test et l'affichage du démarrage restent tels quels.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
