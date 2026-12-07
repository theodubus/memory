# Le prompt de la mise à jour du socle sur turtle_survival

À coller dans une session de turtle_survival, qui ne lit pas ce dépôt.
Le projet a été équipé du socle le 30 novembre, en adoption, avec un
adaptateur qui lui est propre (J-2026-11-30-A). Théo a dit à son agent
qu'il pouvait fusionner lui-même ses pull requests, et demande ce prompt
(D-0260, J-2026-11-30-G).

Il suit le prompt de chess (`docs/fabrication/chess/prompt-mise-a-jour.md`),
sans le relevé d'après, propre à chess. Le hook de l'agent ne lit pas la
conversation : la fusion par l'agent tient à la ligne `tools` de la
section `[irreversible]` de la politique du projet (ADR-0103), que seul
Théo écrit. Le prompt la fait vérifier, et dire si elle manque.

Le 30 novembre, turtle_survival a suivi ce prompt et reçu toutes les
notes jusqu'à `2026-11-30-a`, dans sa pull request 7 (J-2026-11-30-I).
Le lot L-0066 le récrit depuis (D-0261) : « Ce qui change » porte les
notes `2026-11-30-b` à `2026-11-30-d`, les trois défauts que
turtle_survival a relevés, et la mise à jour ferme ses besoins B-0019,
B-0020 et B-0021, que D-0261 dit fermés par elle. Le prompt dit aussi
qu'il ne vaut que pour la mise à jour : son agent en avait recopié des
phrases dans ses consignes durables (J-2026-11-30-I).

Le 7 décembre, le lot L-0076 le récrit pour la livraison de JA-0006
(B-0432, D-0284) : « Ce qui change » porte toutes les notes que
turtle_survival n'a pas reçues, de `2026-11-30-b` à `2026-12-07-p` ; les
trois premiers points restent ses trois défauts, le reste est rangé par
thème, une note sans geste pour lui en une phrase, aucune omise. Les
étapes de la mise à jour ne changent pas.

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Lis d'abord ce qui change, puis fais la mise à jour. Ce prompt, comme le précédent, ne vaut que pour cette mise à jour : n'en recopie rien dans tes consignes durables.

## Ce qui change depuis ta version

Ta version date du 30 novembre, ta pull request 7 : tu as toutes les notes de version jusqu'à 2026-11-30-a. L'installeur t'imprimera celles que ta copie n'a pas ; ce qui suit dit ce qu'elles changent pour turtle_survival, et chaque point finit par les identifiants des notes qu'il couvre. Le détail d'une note se lit dans .socle/engine/socle/CHANGES.md une fois la mise à jour faite. Les trois premiers points sont les défauts que tu as relevés dans tes besoins B-0019, B-0020 et B-0021 : la mise à jour les ferme.

### Tes trois défauts

1. La détection du langage (B-0019). Sans manifeste reconnu, l'installeur concluait à Python sur les fichiers du moteur copié sous .socle/, et posait .socle/adapters/python.toml dans ton projet. Il ne compte plus que les fichiers du projet, et relancé sans --adapter, il garde ton adaptateur tel quel. La ligne de .socle/adapters/python.toml que ton verrou garde peut-être sous [installed] s'en va : le verrou, protégé, change à la mise à jour et se cite dans sa demande avec les autres fichiers protégés. (2026-11-30-b)
2. Le corps d'un test de Playwright (B-0020). Le lecteur de tests prenait la déstructuration des fixtures (async ({ page }) => {, ou les détails passés avant elle, { tag: … }) pour le début du corps, et tests.creux refusait le test comme sans assertion. Il ne la prend plus. Si tests.creux n'est dans la liste warn_only de la section [adoption] de tes garde-fous que pour cela, l'en retirer durcit un garde-fou, ce qui t'est libre : fais-le dans un commit à part, après la mise à jour, s'il passe. (2026-11-30-c)
3. Remplacer ton adaptateur (B-0021). .socle/adapter.toml est protégé : relancé avec --adapter <fichier.toml> de son langage et d'un autre texte, l'installeur le garde, et dit chaque fichier protégé à citer avec son empreinte nouvelle, l'adaptateur et les workflows du socle quand ils en changent. Une demande qui les cite, chacun sur sa ligne, et donne à lire le fichier, que je valide ; puis l'installeur relancé depuis le projet avec le même --adapter (python3 .socle/socle install --target . --adapter <fichier.toml>) le remplace, sans que tu écrives un fichier protégé ni que la CI rougisse entre deux gestes. Pas pour cette mise à jour : si ton adaptateur a encore besoin d'un changement, propose-le-moi après elle, par cette voie. (2026-11-30-d)

### L'installeur

4. La fenêtre de compactage. Claude Code borne par défaut le contexte d'une session à 400 000 jetons, et la compacte avant, au milieu d'un lot. L'installeur pose dans .claude/settings.json, pour six modèles à 1M (Claude Fable 5.2, Opus 5.5 et 5, Sonnet 5.5 et 5, Haiku 5.5), modelSettings.<modèle>.autoCompactWindow à 1000000, sans toucher au reste du fichier ; il ne le réécrit plus quand son contenu ne change pas. Une fenêtre que tu as réglée toi-même se garde, et il la nomme : dis-le-moi alors. Ce fichier, protégé, change : cite-le dans la demande avec les autres fichiers protégés. (2026-12-07-p)
5. La section du socle d'AGENTS.md, que l'installeur régénère, dit en tête la langue des messages, des récaps, des demandes et de la mémoire : celle de ta mémoire. (2026-12-06-b)
6. La politique. L'installeur montre l'écart entre ta politique et son gabarit, sans l'appliquer ; tu y verras les lignes commentées d'un réglage nouveau, [handoff] week_ceiling : le plafond de la semaine au-delà duquel une passation programmée recule son départ à la remise à zéro de la semaine (75 sans réglage ; à 100, la semaine ne borne plus). La politique est à moi seul : n'y touche pas, et ce point te dispense de me le redire. (2026-12-05-d)

### La reprise et la passation

7. Reprendre. Sur une demande de reprendre, la section du socle te fait lancer git fetch --prune origin, puis python3 .socle/socle handoff check, et suivre les étapes numérotées que la garde imprime quand elle accepte : ce que devient la pull request selon ta branche (la tienne, main, ou celle d'une autre session, où tu ne pousses pas : sa pull request ouverte se fusionne d'abord, ou s'attend ; sans pull request ouverte, tu ouvres la tienne, qui porte ses commits), le premier commit, prune-branches, la chaîne. Le skill socle-handoff ne se charge plus que sur un refus de la garde, ou pour écrire une passation. (2026-12-05-h, 2026-12-07-a, 2026-12-07-b, 2026-12-07-i, 2026-12-07-l)
8. La garde dit quand la session d'avant a continué après sa passation sans la réécrire, au lieu d'« une autre session travaille sur le projet » ; la fin de tour avertit d'une passation qu'un commit poussé après elle rend caduque, avec la voie : la réécrire (python3 .socle/socle handoff write) dans un commit poussé, puis relancer la garde. (2026-12-05-e, 2026-12-07-c)
9. Les réveils de reprise. Un tour qui finit en m'attendant, sans lot en cours ni attente bornée, retire les siens, et un tour n'en arme qu'en laissant du travail à reprendre ; ceux d'une session archivée de turtle_survival se désactivent sans me le demander, et le récap le dit. (2026-12-05-g)

### Les lots et le backlog

10. Sans lot en cours, l'état le dit (« lot : aucun en cours ») et donne les commandes qui en forment et en démarrent un ; chaque tâche prête dit son besoin, et la feuille de route la montre sous « Maintenant ». (2026-12-06-c, 2026-12-07-e)
11. Un prochain jalon sans rien de prêt ni rien d'attendu de moi se signale, dans l'état et la feuille de route : découpe alors ses besoins en tâches, ou pose la demande de ce qui manque. (2026-12-06-d)
12. Un jalon porte un rang (rang : 1), que je pose ; quand l'état dit deux jalons rangés par leur numéro, faute d'après ou de rang entre eux, demande-moi leur ordre. (2026-12-07-f)
13. L'après d'un lot neuf nomme ses tâches, et un lot ouvert seulement s'il doit être clos avant lui. (2026-12-06-a)
14. Le coût d'un lot. socle start et socle close --usage prennent, pour chaque fenêtre, sa remise à zéro (--usage 26@<remise>,40@<remise>) ; un lot à cheval sur deux fenêtres a un coût inconnu, et non plus un coût faux. La session enchaîne le lot suivant tant que (C − B) × N reste sous 5 millions de jetons (C, le contexte de la conversation ; B, celui où elle a commencé son premier lot ; N, les appels du modèle estimés du lot suivant), et non plus sous 150 000 jetons de contexte ; la clôture note N. (2026-12-06-e, 2026-12-07-k)
15. Un sous-agent qu'une interruption de ma part a arrêté se relance, ou se poursuit par un message, sans me le demander, sauf si je dis d'arrêter. (2026-12-07-o)

### Les contrôles et les hooks

16. tests.attendus ne compte plus parmi les valeurs changées d'un test la chaîne seule qui ouvre son corps, sa documentation. (2026-12-07-m)
17. verify --fast juge aussi la plage que le push enverra, depuis ta branche distante : un refus du push se voit avant le commit. (2026-12-07-j)
18. La fin de tour laisse passer un message qui nomme des jalons en prose, et n'exige plus la feuille de route d'une clôture de lot défaite dans le tour. (2026-12-05-c, 2026-12-07-d)
19. Un message de commit donné par -m ou -F garde ses lignes en #, les trailers à la fin, et le push ne se refuse plus pour elles. (2026-12-05-b)
20. socle new journal passe au fichier suivant du journal avec une marge de 8 000 octets ; une consigne levée rangée au journal ne fait plus refuser sa copie : une consigne laissée dans tes consignes pour ce refus se range au prochain socle archive. (2026-12-07-g, 2026-12-07-h)
21. socle consumption imprime ses lignes à zéro, et la table des fenêtres closes, « Aucune sur la période lue. » quand elle est vide : chaque mesure se lit, zéro compris. Le dossier de revue ne cite plus en texte un fichier binaire qu'approuve une décision de séance. (2026-12-05-a, 2026-12-07-n)

## La mise à jour

1. Si le clone est superficiel (git rev-parse --is-shallow-repository répond true), complète son historique : git fetch --unshallow.
2. Supprime un /tmp/socle resté d'avant, puis clone le socle à jour :
   git clone --depth 1 https://github.com/theodubus/socle /tmp/socle
3. À la racine du dépôt, sur la branche de ta pull request ouverte s'il y en a une (une seule pull request ouverte à la fois), sinon sur une branche de travail neuve, partie de main :
   PYTHONPATH=/tmp/socle python3 -m socle install --target .
   Ne redonne ni l'adaptateur ni --owner : ceux du projet sont en place, et l'installeur les garde.
4. Fais ce que demande chaque note de version que l'installeur imprime en entier. Lis ensuite le reste de sa sortie, et vérifie :
   - qu'il n'annonce pas d'adaptateur python, et que .socle/adapters/python.toml n'existe pas ;
   - sa ligne sur CODEOWNERS ;
   - la taille de python3 .socle/socle state (python3 .socle/socle state | wc -c, sous 9 500), et s'il finit par une ligne « !! coupé » ;
   - que ni ta politique, ni ton adaptateur, ni la section [adoption] de tes garde-fous n'ont changé.
5. Suis, dans leur ordre, les étapes « Et maintenant » de l'installeur : d'abord la demande qui cite chaque fichier protégé changé avec son empreinte, poussée seule ; puis les fichiers, commités et poussés, que je lirai dans la pull request avant de répondre.
6. Ferme B-0019, B-0020 et B-0021 (python3 .socle/socle close <ID>) dans le commit des fichiers de la mise à jour, après avoir vu chacun corrigé : pour B-0019, le premier point de l'étape 4 ; pour B-0020, python3 .socle/socle check --only tests.creux sur tes tests de Playwright ; pour B-0021, la voie que dit la sortie de python3 .socle/socle help, section « Remplacer l'adaptateur ». Un besoin que tu ne vois pas corrigé reste ouvert : dis-moi pourquoi.
7. Ouvre la pull request, et dis-moi ce qui me revient.
8. Une fois ma réponse à la demande consignée et poussée, la porte : python3 .socle/socle ci passe. Il lance les étapes de ton adaptateur, puis les contrôles contre la base et l'auto-test, et suffit seul ; avant ma réponse, il échoue sur protege.fichiers, par construction. Donne-moi sa durée. Ne fusionne pas cette pull request : elle change des fichiers protégés, je la fusionne après avoir lu ton compte rendu.

Rends-moi compte, court : les notes de version que l'installeur t'a données en entier, et ce que tu en as fait ; ce qu'il a dit de l'adaptateur, mot pour mot ; sa ligne sur CODEOWNERS, mot pour mot ; la taille de l'état avant et après, et s'il est coupé ; les fichiers protégés changés ; B-0019, B-0020 et B-0021, fermés ou non, et pourquoi ; chaque refus du hook pendant la mise à jour, avec sa commande ; les lignes « CI » et « branche » de l'état après le push, et si l'état me donne une action ; si la ligne tools de la section [irreversible] de ta politique est encore commentée ; tout ce qui t'a gêné.
````
