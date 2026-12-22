<!-- socle: couche=decisions zone=publique -->
# ADR-0162 — Un garde-fou assoupli sous une demande en attente se commite et se pousse, la CI le refusant jusqu'à la réponse

> statut : acceptée · date : 2026-12-22 · source : B-0497@c60c85b3, T-0347@8c64456c, D-0071@9b06b40c, D-0147@ffd624cc, J-2026-12-22-M@f7e5ae45 · lu : decisions@04540e98

## Contexte

Un changement que seule la réponse de l'humain permet attend quelque part.
Théo a choisi deux fois qu'il attende dans la pull request, où il le lit :
pour un fichier protégé (D-0071@9b06b40c), puis pour une valeur attendue
(D-0147@ffd624cc). Un garde-fou assoupli n'avait pas cette voie. Chez
JustCook, le 22 décembre, le plafond des skills devait monter avec la mise à
jour : la clé et quatre fichiers sont restés dans le conteneur, et il a
répondu sans les voir.

## Décision

`cliquet.garde-fous` applique la même règle, aux mêmes conditions
(`_en_attente`) : la demande est sans réponse, poussée telle quelle, et cite
la clé, celle que le refus nomme. À la fin du tour, l'assouplissement
n'est plus qu'un avertissement. Au commit et au push de même, si la branche
par défaut exige la CI du socle avant toute fusion ; sinon il attend dans
l'arbre. La CI de la pull request le refuse jusqu'à la réponse, et une demande qui ne
cite pas la clé ne couvre rien.

L'agent décide seul : le principe est celui que Théo a choisi deux fois, et
la règle se retire en quelques lignes. Le modèle de menace est dans B-0497.

## Conséquences

L'humain lit l'assouplissement dans la pull request avant de répondre, et
une mise à jour part entière. La pull request reste rouge pendant l'attente,
avec le reste du travail qu'elle porte. Se défait en retirant la branche
`_en_attente` du contrôle.
