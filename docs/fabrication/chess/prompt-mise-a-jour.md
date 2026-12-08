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

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Lis d'abord ce qui change, puis fais la mise à jour. Ce prompt ne vaut que pour cette mise à jour : n'en écris rien dans tes consignes durables.

## Ce qui change depuis ta version

Ta version date du 30 novembre, ta pull request 335 : tu as toutes les notes de version jusqu'à 2026-11-30-a. L'installeur t'imprimera celles que ta copie n'a pas ; ce qui suit dit ce qu'elles changent pour chess, et chaque point finit par les identifiants des notes qu'il couvre. Le détail d'une note se lit dans .socle/engine/socle/CHANGES.md.

### L'installeur

1. La détection du langage. Sans manifeste reconnu, l'installeur concluait à Python sur les fichiers du moteur copié sous .socle/ ; il ne compte plus que ceux du projet, et un projet équipé dont rien ne dit le langage garde son adaptateur. Chess a son Cargo.toml : rien n'y change pour toi. (2026-11-30-b)
2. Remplacer ton adaptateur. .socle/adapter.toml est protégé : relancé avec --adapter <fichier.toml> de son langage et d'un autre texte, l'installeur le garde, et dit chaque fichier protégé à citer avec son empreinte nouvelle, l'adaptateur et les workflows du socle quand ils en changent. Une demande qui les cite, chacun sur sa ligne, et donne à lire le fichier, que je valide ; puis l'installeur relancé depuis le projet avec le même --adapter (python3 .socle/socle install --target . --adapter <fichier.toml>) le remplace, sans que tu écrives un fichier protégé ni que la CI rougisse entre deux gestes. Pas pour cette mise à jour : ton adaptateur reste tel quel. (2026-11-30-d)
3. La fenêtre de compactage. Claude Code borne par défaut le contexte d'une session à 400 000 jetons, et la compacte avant, au milieu d'un lot. L'installeur pose dans .claude/settings.json, pour six modèles à 1M (Claude Fable 5.2, Opus 5.5 et 5, Sonnet 5.5 et 5, Haiku 5.5), modelSettings.<modèle>.autoCompactWindow à 1000000, sans toucher au reste du fichier ; il ne le réécrit plus quand son contenu ne change pas. Une fenêtre que tu as réglée toi-même se garde, et il la nomme : dis-le-moi alors. Ce fichier, protégé, change : cite-le dans la demande avec les autres fichiers protégés. (2026-12-07-p)
4. La section du socle d'AGENTS.md, que l'installeur régénère, dit en tête la langue des messages, des récaps, des demandes et de la mémoire : celle de ta mémoire. (2026-12-06-b)
5. La politique. L'installeur montre l'écart entre ta politique et son gabarit, sans l'appliquer ; tu y verras les lignes commentées d'un réglage nouveau, [handoff] week_ceiling : le plafond de la semaine au-delà duquel une passation programmée recule son départ à la remise à zéro de la semaine (75 sans réglage ; à 100, la semaine ne borne plus). La politique est à moi seul : n'y touche pas, et ce point te dispense de me le redire. (2026-12-05-d)

### La reprise et la passation

6. Reprendre. Sur une demande de reprendre, la section du socle te fait lancer git fetch --prune origin, puis python3 .socle/socle handoff check, et suivre les étapes numérotées que la garde imprime quand elle accepte : ce que devient la pull request selon ta branche (la tienne, main, ou celle d'une autre session, où tu ne pousses pas : sa pull request ouverte se fusionne d'abord, ou s'attend ; sans pull request ouverte, tu ouvres la tienne, qui porte ses commits), le premier commit, prune-branches, la chaîne. Le skill socle-handoff ne se charge plus que sur un refus de la garde, ou pour écrire une passation. (2026-12-05-h, 2026-12-07-a, 2026-12-07-b, 2026-12-07-i, 2026-12-07-l)
7. La garde dit quand la session d'avant a continué après sa passation sans la réécrire, au lieu d'« une autre session travaille sur le projet » ; la fin de tour avertit d'une passation qu'un commit poussé après elle rend caduque, avec la voie : la réécrire (python3 .socle/socle handoff write) dans un commit poussé, puis relancer la garde. (2026-12-05-e, 2026-12-07-c)
8. Les réveils de reprise. Un tour qui finit en m'attendant, sans lot en cours ni attente bornée, retire les siens, et un tour n'en arme qu'en laissant du travail à reprendre ; ceux d'une session archivée de chess se désactivent sans me le demander, et le récap le dit. (2026-12-05-g)

### Les lots et le backlog

9. Sans lot en cours, l'état le dit (« lot : aucun en cours ») et donne les commandes qui en forment et en démarrent un ; chaque tâche prête dit son besoin, et la feuille de route la montre sous « Maintenant ». (2026-12-06-c, 2026-12-07-e)
10. Un prochain jalon sans rien de prêt ni rien d'attendu de moi se signale, dans l'état et la feuille de route : découpe alors ses besoins en tâches, ou pose la demande de ce qui manque. (2026-12-06-d)
11. Un jalon porte un rang (rang : 1), que je pose ; quand l'état dit deux jalons rangés par leur numéro, faute d'après ou de rang entre eux, demande-moi leur ordre. (2026-12-07-f)
12. L'après d'un lot neuf nomme ses tâches, et un lot ouvert seulement s'il doit être clos avant lui. (2026-12-06-a)
13. Le coût d'un lot. socle start et socle close --usage prennent, pour chaque fenêtre, sa remise à zéro (--usage 26@<remise>,40@<remise>) ; un lot à cheval sur deux fenêtres a un coût inconnu, et non plus un coût faux. La session enchaîne le lot suivant tant que (C − B) × N reste sous 5 millions de jetons (C, le contexte de la conversation ; B, celui où elle a commencé son premier lot ; N, les appels du modèle estimés du lot suivant), et non plus sous 150 000 jetons de contexte ; la clôture note N. (2026-12-06-e, 2026-12-07-k)
14. Un sous-agent qu'une interruption de ma part a arrêté se relance, ou se poursuit par un message, sans me le demander, sauf si je dis d'arrêter. (2026-12-07-o)

### Les contrôles et les hooks

15. Le corps d'un test JavaScript. Le lecteur de tests prenait la déstructuration de ses paramètres (async ({ page }) => {, ou un objet passé avant lui) pour le début de son corps, et tests.creux pouvait refuser comme sans assertion un test qui en a. Il ne la prend plus. Si un test de ton interface n'était toléré, ou réécrit, que pour cela, dis-le-moi. (2026-11-30-c)
16. tests.attendus ne compte plus parmi les valeurs changées d'un test la chaîne seule qui ouvre son corps, sa documentation. (2026-12-07-m)
17. verify --fast juge aussi la plage que le push enverra, depuis ta branche distante : un refus du push se voit avant le commit. (2026-12-07-j)
18. La fin de tour laisse passer un message qui nomme des jalons en prose, et n'exige plus la feuille de route d'une clôture de lot défaite dans le tour. (2026-12-05-c, 2026-12-07-d)
19. Un message de commit donné par -m ou -F garde ses lignes en #, les trailers à la fin, et le push ne se refuse plus pour elles. (2026-12-05-b)
20. socle new journal passe au fichier suivant du journal avec une marge de 8 000 octets ; une consigne levée rangée au journal ne fait plus refuser sa copie : une consigne laissée dans tes consignes pour ce refus se range au prochain socle archive. (2026-12-07-g, 2026-12-07-h)
21. socle consumption imprime ses lignes à zéro, et la table des fenêtres closes, « Aucune sur la période lue. » quand elle est vide : ton relevé d'après lira chaque mesure, zéro compris. Le dossier de revue ne cite plus en texte un fichier binaire qu'approuve une décision de séance. (2026-12-05-a, 2026-12-07-n)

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
