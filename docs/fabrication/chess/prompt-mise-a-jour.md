# Le prompt de la mise à jour du socle sur chess

> Sans objet depuis le 21 décembre 2026 (D-0337) : le pilote se met à
> jour par « mets à jour le socle » dans une de ses sessions, que mène le
> skill `socle-update` qu'il a reçu le 15 décembre. Ce prompt reste pour
> l'histoire des mises à jour d'avant.

À coller dans une session de chess, qui tourne sur un autre compte et ne lit
pas ce dépôt. Il met à jour le socle installé le 29 novembre
(`docs/fabrication/chess/mise-a-jour-2026-11-29.md`) vers la version
publiée, et dit à l'agent de chess ce qui change pour lui, comme Théo l'a
demandé.

Récrit le 28 novembre pour la mise à jour suivante (T-0229) : celle du
28 novembre a suivi la version de L-0057, et chess a reçu toutes les
notes jusqu'à `2026-11-27-l`. Les points d'ici ne couvrent que les notes
d'après elle, dans `engine/socle/CHANGES.md`. Chaque point dit la règle
d'aujourd'hui et finit par les identifiants des notes qu'il couvre ; d'une
note qu'une plus récente remplace, il ne garde que la règle qui reste.
Chaque point vaut dans une session cloud de chess, où le proxy refuse la
suppression d'une branche. Le prompt reste cumulatif : d'ici la mise à
jour, chaque lot qui change ce que chess reçoit ajoute sa note au point de
son thème (J-2026-11-13-L). Il ne fait pas écrire un même texte dans deux
entrées, ni vérifier sur un clone fabriqué ce qu'un test joue déjà
(J-2026-11-28-A).

Le 29 novembre, le lot L-0064 y ajoute la section du relevé d'après, que
la première séance ordinaire de chess fera sur la version à jour : il
dira si le socle est dans l'état satisfaisant de JA-0006 (D-0249). Il se
juge critère par critère, chacun par sa mesure, sa valeur d'avant et son
verdict ; un constat ne vient que rattaché au critère qu'il contredit
(D-0250, T-0235). Il se mesure par `socle consumption` (D-0251), la
section disant qui compte chaque nature d'appel, la commande ou chess à
la main, pour que le coût fixe se compare sur la même base que les 37 %
du 28 novembre (D-0253). Il liste un par un les appels que le socle a
fait faire, avec ce que chacun a servi (B-0394, T-0243).

Le 29 novembre, chess a suivi ce prompt et reçu toutes les notes jusqu'à
`2026-11-29-f` (`docs/fabrication/chess/mise-a-jour-2026-11-29.md`) ;
quatre de ses gênes étaient des fautes du prompt, corrigées ici
(J-2026-11-29-AD) : la tâche seule recopie la section du relevé, le
besoin y renvoyant ; la vérification des garde-fous vaut pour un projet
sans constat toléré ; la porte, `socle ci` seul, qui couvre les deux
autres commandes, se lance après la réponse à la demande. Le premier
lot qui change ce que chess reçoit récrit « Ce qui change » depuis la
note `2026-11-29-f`.

Le 30 novembre, le lot L-0065 le récrit ainsi (B-0406, D-0259) : « Ce
qui change » ne porte que la note `2026-11-30-a`, la fusion par `gh api`
dans une session sans le serveur GitHub. Chess a ouvert le besoin du
relevé d'après et sa tâche le 29 novembre, et la tâche recopie la
section du relevé : le prompt ne les fait plus ouvrir, et la section en
sort ; son texte reste dans l'historique de ce fichier, au commit de
L-0064.

Le 30 novembre, chess a suivi ce prompt et reçu toutes les notes jusqu'à
`2026-11-30-a`, dans sa pull request 335 (J-2026-11-30-J). Le lot L-0066
le récrit depuis (D-0261) : « Ce qui change » porte les notes
`2026-11-30-b` à `2026-11-30-d`, les trois défauts relevés dans
turtle_survival. Le prompt dit aussi qu'il ne vaut que pour la mise à
jour : l'agent de turtle_survival en avait recopié des phrases dans ses
consignes durables (J-2026-11-30-I).

Le 7 décembre, le lot L-0076 le récrit pour la livraison de JA-0006
(B-0432, D-0284) : « Ce qui change » porte toutes les notes que chess
n'a pas reçues, de `2026-11-30-b` à `2026-12-07-p`, rangées par thème ;
une note sans geste pour chess y tient en une phrase, et aucune n'est
omise. Les étapes de la mise à jour ne changent pas.

Le 8 décembre, chess a suivi ce prompt et reçu toutes les notes jusqu'à
`2026-12-07-p` (J-2026-12-08-C). Deux de ses gênes étaient des fautes
du prompt : il situait sa copie à `2026-11-30-a` quand elle avait déjà
`2026-11-30-d`, et son étape 6 visait un relevé clos dès le
29 novembre. Le 14 décembre, le lot L-0078 le récrit selon la règle de
`delegate-lot` (B-0435) : le prompt ne dit plus la copie en place, que
l'installeur dit à l'agent de chess sur sa ligne « mise à jour : moteur
… » ; chacun de ses points ne vaut que si l'installeur imprime l'une de
ses notes. « Ce qui change » porte les notes `2026-12-14-a` à
`2026-12-14-g` ; les lots suivants y ajoutent les leurs. Le lot L-0079
y ajoute `2026-12-14-h` à `2026-12-14-k`, les sessions cloud, et le
point qui fait proposer à Théo de lever la consigne que chess tenait en
attendant (retours 3 à 5 du 14 décembre, J-2026-12-14-A). Le lot L-0080
y ajoute `2026-12-15-a` et `2026-12-15-b`, la fin de tour ; le lot
L-0081, `2026-12-15-c` et `2026-12-15-d`, le nom des sessions ; le lot L-0082 borne
la liste de `2026-12-15-d` aux dix sessions les plus récentes.

Le 15 décembre, le lot L-0083 le réduit (B-0450, ADR-0143) : le skill
`socle-update` du produit porte la marche à suivre, et l'installeur
imprime les notes. Le prompt fait lire le skill dans le clone du socle,
la mise à jour qui le pose ne le trouvant pas encore dans chess, et ne
garde que le supplément de l'atelier : le point de la consigne que chess
tenait en attendant le socle, qui finit par les notes qu'il couvre ; ne
pas fusionner ; la forme du compte rendu. « Ce qui change » et les
étapes en sortent ; l'historique du fichier les garde.

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session : supprime un /tmp/socle resté d'avant, clone le socle (git clone --depth 1 https://github.com/theodubus/socle /tmp/socle), puis lis /tmp/socle/socle/templates/skills/socle-update/SKILL.md et suis-le ; l'installeur le pose ensuite dans ce dépôt. Ce message ne vaut que pour cette mise à jour : n'en écris rien dans tes consignes durables.

En plus du skill :
1. Si l'installeur t'imprime l'une des notes 2026-12-14-h, 2026-12-14-i ou 2026-12-14-j, en entier ou par son titre : la consigne que tu tenais en attendant le socle, sur le nom des sessions, le compte rendu à la créatrice et « Pour toi », n'a plus d'objet si ces trois notes la couvrent ; propose-moi alors de la lever, par une demande. (2026-12-14-h, 2026-12-14-i, 2026-12-14-j)
2. Ne fusionne pas la pull request : je la fusionne après avoir lu ton compte rendu.

Rends-moi compte selon le skill, et en plus : la ligne de l'installeur sur CODEOWNERS, mot pour mot ; la taille de python3 .socle/socle state avant et après (python3 .socle/socle state | wc -c, sous 9 500) ; si --protected a écrit toutes les lignes de la demande ; la durée de python3 .socle/socle ci ; les lignes « CI » et « branche » de l'état après le push, et si l'état me donne une action ; si ta session a l'outil de fusion du serveur GitHub.
````
