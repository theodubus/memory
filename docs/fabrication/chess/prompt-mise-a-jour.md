# Le prompt de la mise à jour du socle sur chess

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

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Lis d'abord ce qui change, puis fais la mise à jour. Ce prompt ne vaut que pour cette mise à jour : n'en écris rien dans tes consignes durables.

## Ce qui change depuis ta version

L'installeur dit, sur sa ligne « mise à jour : moteur … », la dernière note de version de ta copie d'avant et celle de la nouvelle, et t'imprime les notes que ta copie n'a pas : en entier celles qui te demandent quelque chose, par leur titre les autres. Ce qui suit dit ce qu'elles changent pour chess. Chaque point finit par les identifiants des notes qu'il couvre, et ne vaut que si l'installeur t'imprime l'une d'elles ; sinon, ta copie l'a déjà : passe-le. Le détail d'une note se lit dans .socle/engine/socle/CHANGES.md.

### La mise à jour elle-même

1. La demande des fichiers protégés. python3 .socle/socle new request "<décision>" --protected pose la demande et écrit dans « Éléments cités » une ligne par fichier protégé changé, son chemin et son empreinte nouvelle, celle que le contrôle attend : plus de lignes extraites à la main de socle check. L'étape « Et maintenant » qui le dit en session cloud donne ses trois cas chacun sur son sous-point : suis celui de chess. (2026-12-14-f)
2. La ligne « mise à jour : moteur … » de l'installeur nomme, à côté de chaque version, la dernière note de la copie d'avant et celle de la nouvelle ; python3 .socle/socle state dit, sur sa ligne « moteur », celle de la copie en place. (2026-12-14-g)
3. Le hook avant push ne lance plus les étapes de ton adaptateur pour une plage qui ne change que la mémoire : le retrait d'une passation, ou la demande d'une mise à jour poussée seule, ne coûte plus des minutes de compilation et de tests. La CI refait tout. (2026-12-14-e)

### La reprise et les branches

4. La garde ne refuse plus la reprise d'un clone en retard sur sa branche dont la passation a été réécrite depuis sur l'origine. (2026-12-14-d)
5. Une branche que l'origine refuse de supprimer, en session cloud, ne revient qu'une fois : l'état me la donne déjà à supprimer, et aucun besoin pour : humain n'est à écrire pour elle. Si un besoin pour : humain ouvert ne demande que de supprimer une telle branche, clos-le (python3 .socle/socle close <ID>). (2026-12-14-b)
6. L'état donne à supprimer tout de suite une branche dont chaque fichier changé est déjà, identique, dans la branche par défaut, en disant que seuls ses commits propres se perdent. (2026-12-14-c)

### Les contrôles

7. Le contrôle des liens retire le paramètre d'un lien relatif (image.gif?v=…), comme l'ancre. (2026-12-14-a)

### Les sessions cloud

8. Le nom de chaque session cloud suit le format que j'ai choisi chez chess, <statut> <JJ/MM HHhMM> · <dépôt> · <lot> · <sujet> : python3 .socle/socle session-title le calcule, la garde d'une passation programmée imprime le nom ⏳ de la session à créer (titre :), et le skill socle-resume te fait nommer ta session à la fin de chaque tour qui agit. L'heure se lit dans le fuseau de [sessions] timezone de tes garde-fous : écris-y timezone = "Europe/Paris", mon heure, dans un commit qui suit celui du moteur nouveau. (2026-12-14-h)
9. La session que crée une passation programmée reçoit en append_system_prompt la consigne que la garde imprime (consigne :) : elle ne rend plus compte à la session qui l'a créée. (2026-12-14-i)
10. Le lien de la session programmée, son heure et la façon de l'arrêter vont sous « Ensuite », jamais sous « Pour toi ». (2026-12-14-j)
11. La session réveillée par sa passation programmée archive, à son premier tour, les sessions terminées de sa chaîne, de créatrice en créatrice ; l'étape « Chaîne » de la garde le dit. (2026-12-14-k)
12. La consigne que tu tenais en attendant le socle, sur le nom des sessions, le compte rendu à la créatrice et « Pour toi », n'a plus d'objet si ces trois notes la couvrent : propose-moi alors de la lever, par une demande. (2026-12-14-h, 2026-12-14-i, 2026-12-14-j)
13. Ta session cloud se nomme dès la première action de son premier tour qui agit, ▶️, et non plus seulement à sa fin ; chaque tour qui agit la renomme encore en finissant. Le skill socle-resume le dit. (2026-12-15-c)
14. À la reprise d'une passation, en session cloud, la garde te fait passer à ✅, parmi les dix sessions les plus récentes du compte, les sessions terminées de chess dont le nom dit encore ✋ ou ▶️, en ne changeant que le signe, une fois leurs sources vérifiées : une étape de plus le dit. (2026-12-15-d)

### La fin de tour

15. La fin de tour refuse un dernier message dont la prose est surtout dans une autre langue que le français, hors du code, des chemins, des citations et des liens : elle demande de le redire en entier en français. (2026-12-15-a)
16. Quand un tour de travail coûte plus dans ta session que dans une session neuve, ce qu'elle relirait pour reprendre déduit, la fin de tour me dit la taille du contexte à chaque tour, et te le dit une fois par session : s'il reste du travail sans moi, range et passe la main ; sinon, dis-le-moi sous « Ensuite ». Le skill socle-batch dit le même critère au début d'un tour qui reprend un lot ouvert sur mon message. (2026-12-15-b)

## La mise à jour

1. Si le clone est superficiel (git rev-parse --is-shallow-repository répond true), complète son historique : git fetch --unshallow.
2. Clone le socle à jour, après avoir supprimé un /tmp/socle resté d'avant :
   git clone --depth 1 https://github.com/theodubus/socle /tmp/socle
3. À la racine du dépôt, sur la branche de ta pull request ouverte s'il y en a une (une seule pull request ouverte à la fois), sinon sur une branche de travail neuve depuis main :
   PYTHONPATH=/tmp/socle python3 -m socle install --target .
   Ne redonne ni l'adaptateur ni --owner : ceux de chess sont en place, et ils sont gardés.
4. Lis les notes de version que l'installeur imprime en entier, et fais ce que chacune demande. Puis lis le reste de ce qu'il dit, et vérifie :
   - sa ligne « mise à jour : moteur … » ;
   - sa ligne sur CODEOWNERS ;
   - python3 .socle/socle state : sa taille (python3 .socle/socle state | wc -c, sous 9 500), et s'il finit par une ligne « !! coupé » ;
   - rien de changé dans ta politique, ton adaptateur ni la section [adoption] de tes garde-fous, ses constats tolérés compris s'il en a.
5. Suis les étapes « Et maintenant » de l'installeur, dans son ordre, et le sous-point de ton cas : la demande posée par python3 .socle/socle new request "<décision>" --protected, poussée seule, puis les fichiers commités et poussés, pour que je les lise dans la pull request avant de répondre.
6. Ouvre la pull request, et dis-moi ce qui me revient.
7. La porte, une fois ma réponse à la demande consignée et poussée : python3 .socle/socle ci passe. Il lance toutes les étapes de ton adaptateur, puis les contrôles contre la base et l'auto-test : il suffit seul. Avant ma réponse, il échoue sur protege.fichiers, par construction. Donne-moi sa durée. Ne fusionne pas la pull request : je la fusionne après avoir lu ton compte rendu.

Rends-moi compte, court : sa ligne « mise à jour : moteur … », mot pour mot ; les identifiants des notes de version qu'il t'a données en entier, et ce que tu en as fait ; si --protected a écrit toutes les lignes de la demande ; sa ligne sur CODEOWNERS, mot pour mot ; la taille de l'état avant et après, et s'il est coupé ; les fichiers protégés changés ; chaque refus du hook pendant la mise à jour, avec sa commande ; les lignes « CI » et « branche » de l'état après le push, et si l'état me donne une action ; si ta session a l'outil de fusion du serveur GitHub ; tout ce qui t'a gêné.
````
