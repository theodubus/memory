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

Le 8 décembre, turtle_survival a suivi ce prompt et reçu toutes les
notes jusqu'à `2026-12-07-p` (J-2026-12-08-C). Deux de ses gênes étaient
des fautes du prompt : il situait sa copie à `2026-11-30-a` quand elle
avait déjà `2026-11-30-d`, et faisait fermer B-0019, B-0020 et B-0021,
déjà fermés. Le 14 décembre, le lot L-0078 le récrit selon la règle de
`delegate-lot` (B-0435) : le prompt ne dit plus la copie en place, que
l'installeur dit à l'agent du projet sur sa ligne « mise à jour : moteur
… » ; chacun de ses points ne vaut que si l'installeur imprime l'une de
ses notes. « Ce qui change » porte les notes `2026-12-14-a` à
`2026-12-14-g` ; les lots suivants y ajoutent les leurs. Les étapes qui
vérifiaient et fermaient ses trois défauts en sortent. Le lot L-0079 y
ajoute `2026-12-14-h` à `2026-12-14-k`, les sessions cloud. Le lot
L-0080 y ajoute `2026-12-15-a` et `2026-12-15-b`, la fin de tour ; le
lot L-0081, `2026-12-15-c` et `2026-12-15-d`, le nom des sessions ; le lot L-0082 borne
la liste de `2026-12-15-d` aux dix sessions les plus récentes.

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Lis d'abord ce qui change, puis fais la mise à jour. Ce prompt, comme le précédent, ne vaut que pour cette mise à jour : n'en recopie rien dans tes consignes durables.

## Ce qui change depuis ta version

L'installeur dit, sur sa ligne « mise à jour : moteur … », la dernière note de version de ta copie d'avant et celle de la nouvelle, et t'imprime les notes que ta copie n'a pas : en entier celles qui te demandent quelque chose, par leur titre les autres. Ce qui suit dit ce qu'elles changent pour turtle_survival. Chaque point finit par les identifiants des notes qu'il couvre, et ne vaut que si l'installeur t'imprime l'une d'elles ; sinon, ta copie l'a déjà : passe-le. Le détail d'une note se lit dans .socle/engine/socle/CHANGES.md une fois la mise à jour faite.

### La mise à jour elle-même

1. La demande des fichiers protégés. python3 .socle/socle new request "<décision>" --protected pose la demande et écrit dans « Éléments cités » une ligne par fichier protégé changé, son chemin et son empreinte nouvelle, celle que le contrôle attend : plus de lignes à recopier à la main. L'étape « Et maintenant » qui le dit en session cloud donne ses trois cas chacun sur son sous-point : suis celui de turtle_survival. (2026-12-14-f)
2. La ligne « mise à jour : moteur … » de l'installeur nomme, à côté de chaque version, la dernière note de la copie d'avant et celle de la nouvelle ; python3 .socle/socle state dit, sur sa ligne « moteur », celle de la copie en place. (2026-12-14-g)
3. Le hook avant push ne lance plus les étapes de ton adaptateur pour une plage qui ne change que la mémoire : le retrait d'une passation, ou la demande d'une mise à jour poussée seule, ne coûte plus leur durée. La CI refait tout. (2026-12-14-e)

### La reprise et les branches

4. La garde ne refuse plus la reprise d'un clone en retard sur sa branche dont la passation a été réécrite depuis sur l'origine. (2026-12-14-d)
5. Une branche que l'origine refuse de supprimer, en session cloud, ne revient qu'une fois : l'état me la donne déjà à supprimer, et aucun besoin pour : humain n'est à écrire pour elle, et la raison gardée du refus perd la ligne de négociation de git. Si un besoin pour : humain ouvert ne demande que de supprimer une telle branche, clos-le (python3 .socle/socle close <ID>). (2026-12-14-b)
6. L'état donne à supprimer tout de suite une branche dont chaque fichier changé est déjà, identique, dans la branche par défaut, en disant que seuls ses commits propres se perdent. (2026-12-14-c)

### Les contrôles

7. Le contrôle des liens retire le paramètre d'un lien relatif (image.gif?v=…), comme l'ancre. (2026-12-14-a)

### Les sessions cloud

8. Le nom de chaque session cloud dit ce que j'ai à y faire, <statut> <JJ/MM HHhMM> · <dépôt> · <lot> · <sujet> : python3 .socle/socle session-title le calcule, la garde d'une passation programmée imprime le nom ⏳ de la session à créer (titre :), et le skill socle-resume te fait nommer ta session à la fin de chaque tour qui agit. L'heure se lit dans le fuseau de [sessions] timezone de tes garde-fous : écris-y timezone = "Europe/Paris", mon heure, dans un commit qui suit celui du moteur nouveau. (2026-12-14-h)
9. La session que crée une passation programmée reçoit en append_system_prompt la consigne que la garde imprime (consigne :) : elle ne rend plus compte à la session qui l'a créée. (2026-12-14-i)
10. Le lien de la session programmée, son heure et la façon de l'arrêter vont sous « Ensuite », jamais sous « Pour toi ». (2026-12-14-j)
11. La session réveillée par sa passation programmée archive, à son premier tour, les sessions terminées de sa chaîne, de créatrice en créatrice ; l'étape « Chaîne » de la garde le dit. (2026-12-14-k)
12. Ta session cloud se nomme dès la première action de son premier tour qui agit, ▶️, et non plus seulement à sa fin ; chaque tour qui agit la renomme encore en finissant. Le skill socle-resume le dit. (2026-12-15-c)
13. À la reprise d'une passation, en session cloud, la garde te fait passer à ✅, parmi les dix sessions les plus récentes du compte, les sessions terminées du projet dont le nom dit encore ✋ ou ▶️, en ne changeant que le signe, une fois leurs sources vérifiées : une étape de plus le dit. (2026-12-15-d)

### La fin de tour

14. La fin de tour refuse un dernier message dont la prose est surtout dans une autre langue que le français, hors du code, des chemins, des citations et des liens : elle demande de le redire en entier en français. (2026-12-15-a)
15. Quand un tour de travail coûte plus dans ta session que dans une session neuve, ce qu'elle relirait pour reprendre déduit, la fin de tour me dit la taille du contexte à chaque tour, et te le dit une fois par session : s'il reste du travail sans moi, range et passe la main ; sinon, dis-le-moi sous « Ensuite ». Le skill socle-batch dit le même critère au début d'un tour qui reprend un lot ouvert sur mon message. (2026-12-15-b)

## La mise à jour

1. Si le clone est superficiel (git rev-parse --is-shallow-repository répond true), complète son historique : git fetch --unshallow.
2. Supprime un /tmp/socle resté d'avant, puis clone le socle à jour :
   git clone --depth 1 https://github.com/theodubus/socle /tmp/socle
3. À la racine du dépôt, sur la branche de ta pull request ouverte s'il y en a une (une seule pull request ouverte à la fois), sinon sur une branche de travail neuve, partie de main :
   PYTHONPATH=/tmp/socle python3 -m socle install --target .
   Ne redonne ni l'adaptateur ni --owner : ceux du projet sont en place, et l'installeur les garde.
4. Fais ce que demande chaque note de version que l'installeur imprime en entier. Lis ensuite le reste de sa sortie, et vérifie :
   - sa ligne « mise à jour : moteur … » ;
   - ce qu'il dit de l'adaptateur ;
   - sa ligne sur CODEOWNERS ;
   - la taille de python3 .socle/socle state (python3 .socle/socle state | wc -c, sous 9 500), et s'il finit par une ligne « !! coupé » ;
   - que ni ta politique, ni ton adaptateur, ni la section [adoption] de tes garde-fous n'ont changé.
5. Suis, dans leur ordre, les étapes « Et maintenant » de l'installeur, et le sous-point de ton cas : d'abord la demande posée par python3 .socle/socle new request "<décision>" --protected, poussée seule ; puis les fichiers, commités et poussés, que je lirai dans la pull request avant de répondre.
6. Ouvre la pull request, et dis-moi ce qui me revient.
7. Une fois ma réponse à la demande consignée et poussée, la porte : python3 .socle/socle ci passe. Il lance les étapes de ton adaptateur, puis les contrôles contre la base et l'auto-test, et suffit seul ; avant ma réponse, il échoue sur protege.fichiers, par construction. Donne-moi sa durée. Ne fusionne pas cette pull request : elle change des fichiers protégés, je la fusionne après avoir lu ton compte rendu.

Rends-moi compte, court : sa ligne « mise à jour : moteur … », mot pour mot ; les notes de version que l'installeur t'a données en entier, et ce que tu en as fait ; si --protected a écrit toutes les lignes de la demande ; ce qu'il a dit de l'adaptateur, mot pour mot ; sa ligne sur CODEOWNERS, mot pour mot ; la taille de l'état avant et après, et s'il est coupé ; les fichiers protégés changés ; chaque refus du hook pendant la mise à jour, avec sa commande ; les lignes « CI » et « branche » de l'état après le push, et si l'état me donne une action ; si la ligne tools de la section [irreversible] de ta politique est encore commentée ; tout ce qui t'a gêné.
````
