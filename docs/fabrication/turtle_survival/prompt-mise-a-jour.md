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

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Lis d'abord ce qui change, puis fais la mise à jour. Ce prompt, comme le précédent, ne vaut que pour cette mise à jour : n'en recopie rien dans tes consignes durables.

## Ce qui change depuis ta version

Ta version date du 30 novembre, ta pull request 7 : tu as toutes les notes de version jusqu'à 2026-11-30-a. L'installeur t'imprimera celles que ta copie n'a pas ; ce qui suit dit ce qu'elles changent pour turtle_survival, et chaque point finit par les identifiants des notes qu'il couvre. Le détail d'une note se lit dans .socle/engine/socle/CHANGES.md une fois la mise à jour faite. Les trois sont les défauts que tu as relevés dans tes besoins B-0019, B-0020 et B-0021 : la mise à jour les ferme.

1. La détection du langage (B-0019). Sans manifeste reconnu, l'installeur concluait à Python sur les fichiers du moteur copié sous .socle/, et posait .socle/adapters/python.toml dans ton projet. Il ne compte plus que les fichiers du projet, et relancé sans --adapter, il garde ton adaptateur tel quel. La ligne de .socle/adapters/python.toml que ton verrou garde peut-être sous [installed] s'en va : le verrou, protégé, change à la mise à jour et se cite dans sa demande avec les autres fichiers protégés. (2026-11-30-b)
2. Le corps d'un test de Playwright (B-0020). Le lecteur de tests prenait la déstructuration des fixtures (async ({ page }) => {, ou les détails passés avant elle, { tag: … }) pour le début du corps, et tests.creux refusait le test comme sans assertion. Il ne la prend plus. Si tests.creux n'est dans la liste warn_only de la section [adoption] de tes garde-fous que pour cela, l'en retirer durcit un garde-fou, ce qui t'est libre : fais-le dans un commit à part, après la mise à jour, s'il passe. (2026-11-30-c)
3. Remplacer ton adaptateur (B-0021). .socle/adapter.toml est protégé : relancé avec --adapter <fichier.toml> de son langage et d'un autre texte, l'installeur le garde, et dit chaque fichier protégé à citer avec son empreinte nouvelle, l'adaptateur et les workflows du socle quand ils en changent. Une demande qui les cite, chacun sur sa ligne, et donne à lire le fichier, que je valide ; puis l'installeur relancé depuis le projet avec le même --adapter (python3 .socle/socle install --target . --adapter <fichier.toml>) le remplace, sans que tu écrives un fichier protégé ni que la CI rougisse entre deux gestes. Pas pour cette mise à jour : si ton adaptateur a encore besoin d'un changement, propose-le-moi après elle, par cette voie. (2026-11-30-d)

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
