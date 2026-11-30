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

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Lis d'abord ce qui change, puis fais la mise à jour. Ce prompt ne vaut que pour cette mise à jour : n'en écris rien dans tes consignes durables.

## Ce qui change depuis ta version

Ta version date du 30 novembre, ta pull request 335 : tu as toutes les notes de version jusqu'à 2026-11-30-a. L'installeur t'imprimera celles que ta copie n'a pas ; ce qui suit dit ce qu'elles changent pour chess, et chaque point finit par les identifiants des notes qu'il couvre. Le détail d'une note se lit dans .socle/engine/socle/CHANGES.md.

### L'installeur

1. La détection du langage. Sans manifeste reconnu, l'installeur concluait à Python sur les fichiers du moteur copié sous .socle/ ; il ne compte plus que ceux du projet, et un projet équipé dont rien ne dit le langage garde son adaptateur. Chess a son Cargo.toml : rien n'y change pour toi. (2026-11-30-b)
2. Remplacer ton adaptateur. .socle/adapter.toml est protégé : relancé avec --adapter <fichier.toml> de son langage et d'un autre texte, l'installeur le garde, et dit chaque fichier protégé à citer avec son empreinte nouvelle, l'adaptateur et les workflows du socle quand ils en changent. Une demande qui les cite, chacun sur sa ligne, et donne à lire le fichier, que je valide ; puis l'installeur relancé depuis le projet avec le même --adapter (python3 .socle/socle install --target . --adapter <fichier.toml>) le remplace, sans que tu écrives un fichier protégé ni que la CI rougisse entre deux gestes. Pas pour cette mise à jour : ton adaptateur reste tel quel. (2026-11-30-d)

### Les tests

3. Le corps d'un test JavaScript. Le lecteur de tests prenait la déstructuration de ses paramètres (async ({ page }) => {, ou un objet passé avant lui) pour le début de son corps, et tests.creux pouvait refuser comme sans assertion un test qui en a. Il ne la prend plus. Si un test de ton interface n'était toléré, ou réécrit, que pour cela, dis-le-moi. (2026-11-30-c)

## La mise à jour

1. Si le clone est superficiel (git rev-parse --is-shallow-repository répond true), complète son historique : git fetch --unshallow.
2. Clone le socle à jour, après avoir supprimé un /tmp/socle resté d'avant :
   git clone --depth 1 https://github.com/theodubus/socle /tmp/socle
3. À la racine du dépôt, sur la branche de ta pull request ouverte s'il y en a une (une seule pull request ouverte à la fois), sinon sur une branche de travail neuve depuis main :
   PYTHONPATH=/tmp/socle python3 -m socle install --target .
   Ne redonne ni l'adaptateur ni --owner : ceux de chess sont en place, et ils sont gardés.
4. Lis les notes de version que l'installeur imprime en entier, et fais ce que chacune demande. Puis lis le reste de ce qu'il dit, et vérifie :
   - sa ligne sur CODEOWNERS ;
   - python3 .socle/socle state : sa taille (python3 .socle/socle state | wc -c, sous 9 500), et s'il finit par une ligne « !! coupé » ;
   - rien de changé dans ta politique, ton adaptateur ni la section [adoption] de tes garde-fous, ses constats tolérés compris s'il en a.
5. Suis les étapes « Et maintenant » de l'installeur, dans son ordre : la demande qui cite chaque fichier protégé changé avec son empreinte, poussée seule, puis les fichiers commités et poussés, pour que je les lise dans la pull request avant de répondre.
6. Le besoin du relevé d'après et sa tâche, que tu as ouverts le 29 novembre, restent tels quels : le relevé se fait toujours sur ta première séance de travail ordinaire, une fois cette mise à jour fusionnée.
7. Ouvre la pull request, et dis-moi ce qui me revient.
8. La porte, une fois ma réponse à la demande consignée et poussée : python3 .socle/socle ci passe. Il lance toutes les étapes de ton adaptateur, puis les contrôles contre la base et l'auto-test : il suffit seul. Avant ma réponse, il échoue sur protege.fichiers, par construction. Donne-moi sa durée. Ne fusionne pas la pull request : je la fusionne après avoir lu ton compte rendu.

Rends-moi compte, court : les identifiants des notes de version qu'il t'a données en entier, et ce que tu en as fait ; sa ligne sur CODEOWNERS, mot pour mot ; la taille de l'état avant et après, et s'il est coupé ; les fichiers protégés changés ; chaque refus du hook pendant la mise à jour, avec sa commande ; les lignes « CI » et « branche » de l'état après le push, et si l'état me donne une action ; si ta session a l'outil de fusion du serveur GitHub ; tout ce qui t'a gêné.
````
