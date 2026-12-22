<!-- socle: couche=decisions zone=publique -->
# ADR-0158 — Le balayage de la reprise archive toute session finie du projet, celles que l'étape de la chaîne laisse comprises, quel que soit leur `status_bucket` hors `working`

> statut : acceptée · date : 2026-12-22 · source : B-0492@3a937f70, T-0343@ebd94cda, B-0480@05110944, ADR-0139@403b0c63, ADR-0142@3bc94e4f · lu : decisions@8863348b

## Contexte

Chez chess, chaque reprise programmée laisse la session d'avant dans la
liste de Théo (B-0492). L'étape `chaine` n'archive qu'une session
`completed` (ADR-0139) ; ADR-0142 gardait ce critère parce qu'archiver
libère un conteneur. Or une session qui programme la suivante finit
parfois `blocked`, une demande y attendant l'humain, ou `review_ready`.
Depuis B-0480, l'étape `renommer` archive toute session du projet qui ne
travaille pas, sans travail non poussé ; mais son texte ne nomme que
celles « que la chaîne n'atteint pas », et l'agent de chess ne l'a pas
appliquée à celles que la chaîne avait atteintes, puis laissées.

## Décision

L'étape `renommer` nomme aussi les sessions que l'étape de la chaîne a
laissées parce que leur `status_bucket` n'est pas `completed`, `blocked`
et `review_ready` compris, même si une question y attend l'humain : la
demande est dans la mémoire, et la session qui reprend la porte. Les
conditions du balayage ne changent pas : la session ne travaille pas,
aucune tâche programmée ne la vise, aucun travail non poussé ne se
perdrait avec son conteneur.

L'étape `chaine` ne change pas. Y remplacer `completed` rendrait les deux
étapes plus proches, mais changerait une valeur attendue d'un test pour le
même résultat : le balayage passe juste après elle.

## Conséquences

Une reprise ne laisse dans la liste de l'humain que la session qui
reprend, celles qui travaillent, qu'une tâche programmée vise ou qui ont
du travail non poussé. Une question posée dans la session archivée se
relit dans la nouvelle, par sa demande ; `unarchive_session` rend la
conversation. Le balayage reste borné aux dix dernières sessions du
compte, et ne s'imprime que si l'adresse du dépôt se déduit. Se défait en
retirant la phrase du gabarit des étapes, dans les deux langues.
