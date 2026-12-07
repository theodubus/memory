<!-- socle: couche=decisions zone=publique -->
# ADR-0137 — La fenêtre de compactage que pose l'installeur : les modèles à 1M que nomme le gabarit des réglages, celle du projet gardée, les réglages écrits seulement à contenu changé

> statut : acceptée · date : 2026-12-07 · source : B-0426@53dabdb9, T-0265@e344754d, D-0282@30534bb3, D-0283@d4d75f11, J-2026-12-07-AR@55a42f9d · lu : decisions@08626243

## Contexte

T-0265 fait poser par l'installeur, dans les réglages de Claude Code du
projet, `modelSettings.<modèle>.autoCompactWindow = 1000000` pour chaque
modèle à 1M que les sessions emploient, modèles de repli compris. La
clé de Théo, dans les réglages de ce dépôt, a porté la limite de
contexte d'une session neuve de 400 000 à 1 000 000 jetons
(J-2026-12-07-AR). Trois choses restaient à trancher : où vit la liste
des modèles, ce que devient une fenêtre que le projet a réglée
lui-même, et la forme du fichier, protégé, que l'installeur réécrivait
à chaque passage, même à contenu égal.

## Décision

La liste vit dans le gabarit des réglages
(`engine/socle/templates/settings.json`, `modelSettings`) : la
génération courante à 1M (Claude Fable 5.2, Opus 5.5, Sonnet 5.5,
Haiku 5.5) et les modèles de repli que la documentation de l'API leur
donne (Opus 5 pour Opus 5.5, Sonnet 5 pour Sonnet 5.5) ; elle se tient à
jour à chaque version, avec sa note.

L'installeur ne pose que la clé `autoCompactWindow` de chaque modèle
de la liste, absente ; les autres réglages du modèle et ceux des
modèles hors de la liste restent. Une fenêtre que le projet a choisie
lui-même se garde, et l'installeur la nomme : seul l'humain change ce
réglage, comme les hooks propres au projet.

Les réglages ne s'écrivent que si leur contenu change : à contenu égal,
le fichier garde la forme que l'humain lui a donnée, et ce fichier
protégé ne demande pas d'approbation pour rien.

## Conséquences

Chaque projet mis à jour reçoit ses réglages changés, donc un fichier
protégé à approuver, une fois. Un modèle neuf entre au gabarit avec la
version qui le nomme. Le défaire : retirer `modelSettings` du gabarit ;
la comparaison du contenu reste utile seule.
