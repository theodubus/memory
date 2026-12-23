<!-- socle: couche=backlog zone=publique -->
# T-0377 — Essayer la fusion automatique de GitHub sur ce dépôt, le hook la laissant passer à l'agent

> statut : fait · origine : J-2026-12-23-Z · besoin : B-0516 · après : D-0367 · ref : D-0363, ce commit · lu : backlog@18713293

La voie est dans B-0516, l'accord de Théo dans D-0363. Le hook laisse passer, sous une politique
qui permet la fusion, la demande de fusion automatique de la pull request de l'agent, et sa
désarmée, dans la forme de la session cloud
(`gh api -X PUT repos/<dépôt>/pulls/<n>/ccr/auto_merge`) : même dépôt, mêmes conditions que la
fusion directe. Le skill `socle-batch` dit quand l'armer (lot relu, clos, rien en attente) et de la
désarmer si une demande se pose ensuite. La fusion directe reste, là où GitHub n'offre pas
l'automatique : un dépôt privé d'un compte gratuit.

L'essai se fait sur la prochaine pull request à fusionner, la case « Allow auto-merge » cochée par
Théo. La 205 n'en est pas une tant que l'étude de la mémoire privée (T-0376) n'est pas tranchée,
sauf si Théo laisse sortir ce qu'elle porte.

**Relevé avant le code** (J-2026-12-23-AA). La route n'a que `PUT`, pour armer, et `DELETE`, pour
désarmer. Elle ne prend pas de commit de tête, contrairement à la fusion directe : le hook lit
donc la tête de la pull request par l'API, et refuse si elle n'est pas le commit local que ce clone
a poussé, ou si GitHub ne répond pas. GitHub n'arme qu'une pull request qui attend encore quelque
chose : l'agent l'arme sitôt poussé, pas une fois la CI verte. `main` n'exige que le travail
« Socle » : la fusion n'attendrait plus celui de Python 3.11, que `delegate-lot` fait attendre ; à
Théo de l'exiger dans les règles de `main` si l'essai marche. Un test de `tests/test_garde.py`
affirme le refus actuel : D-0367. La consigne à l'agent va dans `delegate-lot` pour l'essai, dans le
skill du produit s'il réussit.

**L'essai** (J-2026-12-23-AG) : refusé par le mode automatique de Claude Code, avant GitHub. La tâche
attend le choix de Théo sur B-0516 : elle se clôt sans son deuxième critère s'il garde la fusion pour
lui, et le hook dit alors s'il garde cette porte.

**L'issue** (J-2026-12-23-AK) : redemandée après la parole de Théo, l'armer passe ; GitHub fusionne la
206 dix-sept minutes plus tard, sur CI verte, et les trois workflows de `main` partent. Le deuxième
critère, qui supposait la réponse, dit maintenant ce que l'essai a montré ; une session programmée
qui fusionne sans rien demander reste le critère de B-0516. La porte du hook reste, et l'agent s'en
sert.

## Fait quand

- [x] Le hook laisse armer et désarmer la fusion automatique de la pull request de l'agent, et la refuse pour un autre dépôt ou sous une politique qui ne permet pas la fusion
- [x] L'essai dit si une session réveillée sans Théo l'arme sans refus : non ; après une parole de lui, oui, et GitHub fusionne sur CI verte
- [x] Les workflows de `main` partent après cette fusion, la distribution comprise
