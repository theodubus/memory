<!-- socle: couche=decisions zone=publique -->
# ADR-0139 — La session réveillée par sa passation programmée archive à son premier tour les sessions terminées de sa chaîne ; l'étape de la chaîne le dit

> statut : acceptée · date : 2026-12-14 · source : B-0441@ae0b1bf7, T-0292@ab1ade9d, D-0289@d16b6147, J-2026-12-14-S@936570af · lu : decisions@d1bee16f

## Contexte

Chaque passation programmée crée une session neuve, et personne
n'archive les anciennes : chez chess, Théo en compte environ 150. Sa
demande (B-0441) : archiver les sessions terminées, mais garder, quand
une session est créée et pas encore lancée, celle d'avant, pour avoir
toujours une session initialisée sous la main. La spécification du
besoin fait archiver ses ancêtres terminés à une session « à la fin
d'une chaîne » : après avoir programmé la suivante, ou quand plus rien
n'est programmé. Ce second moment n'a pas de point unique : c'est le
dernier tour d'une session, que rien ne marque. Les skills sont presque
pleins (D-0289).

## Décision

La session réveillée par sa passation programmée archive, à son premier
tour, les sessions terminées de sa chaîne : de créatrice en créatrice
(`parent_session_id`), jusqu'à la première archivée ou sans créatrice,
chacune dont `status_bucket` est `completed`, sans travail non poussé
(`unpushed_work`) et qu'aucune tâche programmée ne vise ; elle se garde. Une session pas encore terminée se
saute, et la suivante la prendra.

La liste de l'humain est celle que la demande veut : pendant l'attente,
la session finie et la session programmée ; une chaîne finie, sa
dernière session. La règle tient en un moment sûr, que la garde marque :
le texte de l'étape `chaine` de la reprise, qu'elle imprime toujours et
qui dit déjà « réveillée par la tâche programmée ». Une étape à part,
imprimée pour la seule passation programmée, aurait changé les étapes
qu'attendent deux tests de la garde.

## Conséquences

Quelques appels au premier tour d'une session programmée, sur un
contexte encore petit : la créatrice et son ancêtre lus, les tâches
programmées listées, une archive. Une session que l'humain ouvre n'a pas
de créatrice et n'archive rien. Archiver se défait pour la conversation
(`unarchive_session`), pas pour le conteneur, qu'il libère : la revue du lot
qui la pose a fait garder une session qui a du travail non poussé, que son
archive perdrait. Défaire la règle : retirer la phrase du gabarit
des étapes.
