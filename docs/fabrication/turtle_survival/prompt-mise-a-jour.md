# Le prompt de la mise à jour du socle sur turtle_survival

À coller dans une session de turtle_survival, qui ne lit pas ce dépôt.
Le projet a été équipé du socle le 30 novembre, en adoption, avec un
adaptateur qui lui est propre (J-2026-11-30-A) : il a toutes les notes de
version jusqu'à `2026-11-29-f`, comme chess. Théo a dit à son agent qu'il
pouvait fusionner lui-même ses pull requests, et demande ce prompt
(D-0260, J-2026-11-30-G).

Il suit le prompt de chess (`docs/fabrication/chess/prompt-mise-a-jour.md`),
sans le relevé d'après, propre à chess. Le hook de l'agent ne lit pas la
conversation : la fusion par l'agent tient à la ligne `tools` de la
section `[irreversible]` de la politique du projet (ADR-0103), que seul
Théo écrit. Le prompt la fait vérifier, et dire si elle manque.

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Lis d'abord ce qui change, puis fais la mise à jour.

## Ce qui change depuis ta version

Le socle de ce dépôt a été installé le 30 novembre : tu as toutes les notes de version jusqu'à 2026-11-29-f. L'installeur t'imprimera la seule que ta copie n'a pas, 2026-11-30-a ; son détail se lit dans .socle/engine/socle/CHANGES.md une fois la mise à jour faite.

### La fusion de tes pull requests

Je t'ai dit que tu pouvais fusionner toi-même tes pull requests. Le hook de l'agent ne le sait que par ta politique : la section [irreversible] de .socle/policy.toml porte une ligne tools, en commentaire à l'installation, la liste des outils externes que le moteur refuse moins la fusion. Décommentée, elle te permet la fusion ; commentée, le hook refuse toute fusion par l'agent, quoi que je t'aie dit dans la conversation, et seul moi peux la décommenter. Lis cette ligne avant la mise à jour, et dis-moi dans ton compte rendu si elle est commentée.

Jusqu'ici, sous une politique qui la permet, seul l'outil de fusion du serveur GitHub de ta session fusionnait ; sans ce serveur, seul gh api joint GitHub, et le hook refusait gh api en PUT comme toute action externe. Désormais, sous une telle politique, le hook laisse passer gh api -X PUT repos/<propriétaire>/<dépôt>/pulls/<n>/merge -f sha=<ta tête>, si trois conditions tiennent : le propriétaire et le dépôt sont ceux de ton origine, écrits en toutes lettres (pas {owner}/{repo}) ; le champ sha est unique et vaut en entier ton commit de tête (git rev-parse HEAD) ; ton clone a poussé ce commit. GitHub ne fusionne alors que la pull request dont c'est la tête. Les conditions de la fusion restent celles du guide : ta propre pull request seulement, la CI verte sur ta tête, la revue faite, aucune demande en attente sur son contenu. Un refus dit la condition qui manque. Restent refusés : gh pr merge, tout autre PUT, PATCH ou DELETE par gh api, et toute fusion sous une politique qui ne la permet pas. Si une fusion par gh api t'est refusée alors que les trois conditions tiennent, rapporte-moi la commande et le refus mot pour mot. (2026-11-30-a)

## La mise à jour

1. Si le clone est superficiel (git rev-parse --is-shallow-repository répond true), complète son historique : git fetch --unshallow.
2. Supprime un /tmp/socle resté d'avant, puis clone le socle à jour :
   git clone --depth 1 https://github.com/theodubus/socle /tmp/socle
3. À la racine du dépôt, sur la branche de ta pull request ouverte s'il y en a une (une seule pull request ouverte à la fois), sinon sur une branche de travail neuve, partie de main :
   PYTHONPATH=/tmp/socle python3 -m socle install --target .
   Ne redonne ni l'adaptateur ni --owner : ceux du projet sont en place, et l'installeur les garde.
4. Fais ce que demande chaque note de version que l'installeur imprime en entier. Lis ensuite le reste de sa sortie, et vérifie :
   - sa ligne sur CODEOWNERS ;
   - la taille de python3 .socle/socle state (python3 .socle/socle state | wc -c, sous 9 500), et s'il finit par une ligne « !! coupé » ;
   - que ni ta politique, ni ton adaptateur, ni la section [adoption] de tes garde-fous n'ont changé.
5. Suis, dans leur ordre, les étapes « Et maintenant » de l'installeur : d'abord la demande qui cite chaque fichier protégé changé avec son empreinte, poussée seule ; puis les fichiers, commités et poussés, que je lirai dans la pull request avant de répondre.
6. Ouvre la pull request, et dis-moi ce qui me revient.
7. Une fois ma réponse à la demande consignée et poussée, la porte : python3 .socle/socle ci passe. Il lance les étapes de ton adaptateur, puis les contrôles contre la base et l'auto-test, et suffit seul ; avant ma réponse, il échoue sur protege.fichiers, par construction. Donne-moi sa durée. Ne fusionne pas cette pull request : elle change des fichiers protégés, je la fusionne après avoir lu ton compte rendu.

Rends-moi compte, court : les notes de version que l'installeur t'a données en entier, et ce que tu en as fait ; sa ligne sur CODEOWNERS, mot pour mot ; la taille de l'état avant et après, et s'il est coupé ; les fichiers protégés changés ; chaque refus du hook pendant la mise à jour, avec sa commande ; les lignes « CI » et « branche » de l'état après le push, et si l'état me donne une action ; si la ligne tools de ta politique est commentée ; si ta session a l'outil de fusion du serveur GitHub ; tout ce qui t'a gêné.
````
