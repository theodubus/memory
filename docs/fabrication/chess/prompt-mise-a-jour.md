# Le prompt de la mise à jour du socle sur chess

À coller dans une session de chess, qui tourne sur un autre compte et ne lit
pas ce dépôt. Il met à jour le socle installé le 28 novembre
(`docs/fabrication/chess/mise-a-jour-2026-11-28.md`) vers la version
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

````text
Mets à jour le socle de ce dépôt depuis son dépôt public, sans ajouter ce dépôt à la session. Lis d'abord ce qui change, puis fais la mise à jour.

## Ce qui change depuis ta version

Ta version date du 28 novembre. L'installeur t'imprimera les notes de version que ta copie n'a pas, en entier celles qui te demandent quelque chose, puis le seul titre des autres. Ce qui suit les regroupe par thème et dit ce qu'elles changent pour chess ; chaque point finit par les identifiants des notes qu'il couvre. Le détail d'une note se lit dans .socle/engine/socle/CHANGES.md.

### La mémoire et le backlog

1. Clore un besoin qui n'a jamais eu de tâche. socle close B-NNNN clôt désormais « fait », en un geste, un besoin qui n'a jamais eu de tâche, une attente levée ou un besoin pour moi, sur sa section « Satisfait quand », qui a au moins une case et les a toutes cochées (ta gêne 1 du 28 novembre, B-0084). Un besoin qui a eu des tâches garde la règle d'avant : closes, l'une au moins faite ; toutes abandonnées, il s'abandonne. socle state ne dit plus « à fermer » qu'un besoin que socle close accepterait. Une attente que rien ne lève encore se met au statut bloqué, qui la sort des besoins à découper, B-0083 par exemple tant que son critère n'est pas constaté. Si une clôture te coûte encore plus d'un geste, rapporte-moi lesquels, et le refus mot pour mot. (2026-11-28-a)
2. Le tri de la réserve par cinq. Au-delà de cinq besoins à placer, socle state garde leur liste mais ne demande à la clôture d'un lot que les cinq plus anciens (sans raison d'abord, puis par trié, puis par identifiant), et dit combien attendent les lots suivants : tes 30 besoins à placer se trient cinq par lot, et reviennent cinq par cinq, jamais d'un bloc (ta gêne 7 du 28 novembre). La clôture d'un jalon exige toujours la réserve entière. (2026-11-28-b)

### Le pilotage et le budget

1. La feuille de route telle quelle. Quand je demande la suite, ou à la clôture d'un lot, colle la sortie entière de python3 .socle/socle roadmap --format markdown, lancée au moment de me la donner, jamais un résumé à toi : la fin de tour refuse désormais un dernier message qui donne ses étapes sous une autre forme (un compte d'avancement comme [1/4] à côté d'un identifiant, ou trois jalons nommés), celui qui porte sa ligne de titre sans, à sa suite, la sortie entière que la commande calcule à ce moment (un résumé, une sortie coupée, ou celle d'avant un changement de ta mémoire), et, après socle close d'un lot, celui qui ne la colle pas, une fois. Le message qui la colle n'a pas à redire ton récap. (2026-11-28-c, 2026-11-29-f)
2. Le coût d'un lot et le départ d'une session. Un lot passe en cours par python3 .socle/socle start L-NNNN --usage <cinq heures>,<semaine> et se clôt par socle close L-NNNN --usage <cinq heures>,<semaine>, l'utilisation de chaque fenêtre en % (la fraction utilization que donne la plateforme, fois 100 ; une fraction est refusée), ou --usage unknown ; la clôture imprime le coût du lot, que ton journal note. Une passation programmée (socle handoff write --scheduled) exige --usage <cinq heures>@<remise à zéro>,<semaine>@<remise à zéro> et calcule elle-même son heure de départ, sur le coût des trois derniers lots mesurés (ou --cost) : la minute qui suit si le lot tient sous 90 % des cinq heures et 75 % de la semaine, sinon la remise à zéro de la fenêtre qui bloque plus cinq minutes ; socle handoff check imprime cette heure, celle du run_once_at (ta gêne 1 du 28 novembre). (2026-11-28-d)
3. La question d'intention. Celle que tu me poses avant de concevoir un besoin ne me demande que mon intention, ce que je veux obtenir, et dit ce qui se passe aujourd'hui, en mots que je comprends sans ton code ni ton raisonnement ; un choix de voie réversible et mesurable ne m'est pas posé : tu le prends et l'écris en ADR. (2026-11-29-e)

### Les refus

1. Le champ d'un refus, recopié. Le quatrième champ d'un refus du journal local des hooks, étage:contrôle, se cite désormais tel quel dans une entrée de la mémoire, nu ou entre accents graves : un type de référence (commit:, fichier:, url:…) ne s'ouvre qu'en début de mot, et un étage du journal n'est pas un dépôt (ton constat 5 du 28 novembre). Une référence après une espace, une parenthèse ou un accent grave reste vérifiée. (2026-11-29-a)
2. Un texte qui cite un chemin protégé. La section du socle de ton AGENTS.md dit désormais qu'il s'écrit par l'outil d'écriture ou d'édition, pas par un script en ligne, que le hook refuse : un refus et un appel de plus, vus deux fois chez toi (ton constat 3 du 28 novembre). (2026-11-29-b)
3. Les commits que le hook avant commit ne voit pas. git revert, git cherry-pick et git merge ne lancent pas ce hook : pour ton commit d'agent, prepare-commit-msg le juge désormais comme lui, la règle d'un commit par commande comprise, puis son message comme commit-msg (sauf une fusion, que git fait suivre de commit-msg). Refusé, le commit laisse ses changements dans l'index : git commit, dans une commande à part, le reprend. Une fusion se juge contre la base qu'aura son commit, et la fusion de la branche par défaut dans ta branche n'est plus refusée à tort. les commits que rejoue git rebase et ceux de git am restent jugés au push (ton constat 2 du 28 novembre). (2026-11-29-c)

### La vérification

1. Un projet Python sans test, sous Python 3.11. verify avertit désormais qu'aucun test n'existe encore aussi quand la commande de tests réussit sans en lancer aucun, comme unittest sous 3.11 (« Ran 0 tests »), et plus seulement quand elle échoue ; rien ne change pour chess, qui a ses tests. (2026-11-29-d)

## La mise à jour

1. Si le clone est superficiel (git rev-parse --is-shallow-repository répond true), complète son historique : git fetch --unshallow.
2. Clone le socle à jour, après avoir supprimé un /tmp/socle resté d'avant :
   git clone --depth 1 https://github.com/theodubus/socle /tmp/socle
3. Sur une branche de travail neuve depuis main, à la racine du dépôt :
   PYTHONPATH=/tmp/socle python3 -m socle install --target .
   Ne redonne ni l'adaptateur ni --owner : ceux de chess sont en place, et ils sont gardés.
4. Lis les notes de version que l'installeur imprime en entier, et fais ce que chacune demande. Puis lis le reste de ce qu'il dit, et vérifie :
   - sa ligne sur CODEOWNERS ;
   - python3 .socle/socle state : sa taille (python3 .socle/socle state | wc -c, sous 9 500), et s'il finit par une ligne « !! coupé » ;
   - rien de changé dans ta politique ni dans ton adaptateur ; ta liste [adoption.tolerated] inchangée.
5. Suis les étapes « Et maintenant » de l'installeur, dans son ordre : la demande qui cite chaque fichier protégé changé avec son empreinte, poussée seule, puis les fichiers commités et poussés, pour que je les lise dans la pull request avant de répondre.
6. La porte, avant de me demander de fusionner : python3 .socle/socle verify --fast --redo, python3 .socle/socle ci et tools/verify.sh --rapide passent. Donne-moi les durées.
7. Ouvre la pull request, et dis-moi ce qui me revient. Ne la fusionne pas : je la fusionne après avoir lu ton compte rendu.

Rends-moi compte, court : les identifiants des notes de version qu'il t'a données en entier, et ce que tu en as fait ; sa ligne sur CODEOWNERS, mot pour mot ; la taille de l'état avant et après, et s'il est coupé ; les fichiers protégés changés ; chaque refus du hook pendant la mise à jour, avec sa commande ; les lignes « CI » et « branche » de l'état après le push, et si l'état me donne une action ; tout ce qui t'a gêné.
````
