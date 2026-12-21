<!-- socle: couche=decisions zone=publique -->
# ADR-0156 — La fenêtre de compactage se pose aussi par la clé générale des réglages : un modèle que la liste ne nomme pas encore la reçoit

> statut : acceptée · date : 2026-12-21 · source : B-0487@d878f55a, T-0338@c7ebc585, ADR-0137@f0d74588, J-2026-12-21-AR@8406daef · lu : decisions@f9fd5867

## Contexte

La liste de modèles d'ADR-0137@f0d74588, posée le 7 décembre, était périmée
quatorze jours plus tard : elle s'arrêtait à la génération 5.5, et une
session sous Opus 5.6 a compacté à 380 000 jetons (B-0487). Chaque
génération demanderait un lot, une note et l'approbation d'un fichier
protégé dans chaque projet. Sans réglage, la fenêtre d'un même modèle
varie d'une session à l'autre (J-2026-12-21-AR).

Claude Code a une clé générale, `autoCompactWindow`, au premier niveau de
ses réglages : la documentation la dit valable pour tout modèle, bornée à
la fenêtre du modèle, et l'aide de la clé par modèle dit que celle-ci la
remplace dans un même fichier. Mesuré le 21 décembre : une session neuve
sous Opus 4.8, que la liste ne nomme pas, a la fenêtre entière, `source` à
`settings`.

## Décision

1. **La liste reste, avec Opus 5.6 et Sonnet 5.6** : le mécanisme mesuré
   couvre la génération que les sessions emploient.
2. **Le gabarit porte aussi la clé générale, à un million** : elle couvre
   les modèles que la liste ne nomme pas, ceux à venir et ceux de repli
   plus anciens.
3. **Une fenêtre générale choisie par le projet se garde**, nommée par
   l'installeur, qui n'ajoute alors aucun modèle : posé dans le même
   fichier, il l'emporterait sur le choix du projet.

## Conséquences

ADR-0137@f0d74588 tient, complétée. Chaque projet mis à jour approuve
une fois ses réglages changés ; une génération nouvelle ne devrait plus
le demander. Le défaire : retirer la clé du gabarit et la branche `generale` de
`fenetres_de_compactage`.
