# Où est passé chaque paragraphe du guide

Le relevé de T-0418 (B-0547) : le guide d'avant le 28 décembre 2026, dont le
texte se lit par `git show 5d42b826:engine/socle/HELP.md`, comptait 80 paragraphes, tables et blocs
de code compris. Chacun a sa place dans l'un des quatre documents :
[la page d'accueil](../../engine/README.md),
[le guide](../../engine/socle/HELP.md),
[le fonctionnement](../../engine/socle/HOW-IT-WORKS.md) et
[la référence](../../engine/socle/REFERENCE.md). Un numéro de section est
celui du document nommé.

Comment il a été fait : un script a découpé l'ancien guide en phrases et
cherché chacune, telle quelle, dans les quatre textes ; celles qu'il ne
trouvait pas ont été relues une à une. La plupart étaient reformulées. Une
trentaine de détails manquaient à la référence : ils y ont été remis.

| N° | Paragraphe d'avant | Document | Où | Aussi |
| --- | --- | --- | --- | --- |
| 1 | Ce guide suit le parcours de l'humain dans un projet… | guide | introduction |  |
| 2 | Le parcours en bref : | guide | table « Pour / Voir » |  |
| 3 | Démarrer | guide | table « Pour / Voir » | le parcours en trois temps devient sept entrées |
| 4 | En session cloud, l'agent installe le socle depuis son… | référence | 1, « En session cloud » | la pull request de l'installation est aussi au guide (1) |
| 5 | Un agent qui travaille dans un worktree du dépôt (un… | référence | 4, « Les worktrees et les sous-agents » |  |
| 6 | Un projet écrit en plusieurs langages a un adaptateur… | référence | 1, « Les langages du projet » |  |
| 7 | Juste après l'installation : | guide | 1 |  |
| 8 | 1. Décrire le projet : python3 .socle/socle init… | guide | 1, étapes 1 à 5 | le détail en référence : 1 (cloud, protection), 4 (« Les branches »), 7 (projet sans source) |
| 9 | Si le projet avait déjà son propre hook SessionStart,… | référence | 1, « Les hooks que le projet avait déjà » |  |
| 10 | Le travail se confie à l'agent comme d'habitude. Au… | guide | 2 | ce que reçoit une session : fonctionnement et référence (2) |
| 11 | Planifier. | guide | 2, « Le vocabulaire du travail » | le détail en référence (2, « Le backlog » ; 4, « Mener un lot ») |
| 12 | Elle a une seule forme, en quatre parties. Maintenant… | référence | 2, « La feuille de route » | le guide (3) n'en garde que la lecture |
| 13 | (bloc) La suite de Fou — 27 novembre | guide | 3 |  |
| 14 | Avec --format markdown, le même texte vient dans un… | référence | 2, « La feuille de route » |  |
| 15 | Spécifications et cas d'essai. | référence | 2, « Les spécifications et les cas d'essai » |  |
| 16 | Prioriser. | référence | 2, « Le backlog » | le geste est au guide (2) |
| 17 | Enchaîner. | guide | 2, « Le rythme » | l'enchaînement en référence (5) |
| 18 | Faire relire. | référence | 4, « Mener un lot » | résumé au fonctionnement |
| 19 | L'historique des revues. | référence | 4, « Mener un lot » |  |
| 20 | La revue de cap. | référence | 4, « Mener un lot » | ce qu'en fait l'humain : guide (4) |
| 21 | Livrer. | référence | 4, « Livrer et fusionner » | le geste est au guide (2) |
| 22 | La fusion par l'agent. | référence | 4, « Livrer et fusionner » | le geste est au guide (5) |
| 23 | L'enchaînement des sessions. | référence | 5, « L'enchaînement » et « La passation et sa garde » | les phrases à dire sont au guide (5) |
| 24 | Le même calcul vaut au début d'un tour qui reprend un… | référence | 5, « La taille du contexte » |  |
| 25 | En session cloud, le nom de chaque session dit ce que… | référence | 5, « Le nom des sessions » | les quatre statuts aussi au guide (3) |
| 26 | Un prototype qu'on ne compte pas fusionner se fait sur… | référence | 4, « Les branches » | le geste est au guide (2) |
| 27 | Chaque intervention de l'agent qui a agi se termine… | guide | 2, « Le récap » |  |
| 28 | « Pour toi : » | guide | 2, « Le récap » |  |
| 29 | Chaque point de « Pour toi » se comprend seul : ce que… | référence | 4, « Le récap » |  |
| 30 | À tout moment, python3 .socle/socle state donne l'état… | guide | 3 |  |
| 31 | Une procédure du projet qui revient, l'agent l'écrit… | référence | 4, « Les skills » | le geste est au guide (5) |
| 32 | Une demande. | guide | 4, « Une demande » |  |
| 33 | - Les réponses de base sont les mêmes dans toute… | référence | 3, « Les demandes » | les réponses aussi au guide (4) |
| 34 | Une question en séance. | référence | 3, « Les demandes » |  |
| 35 | Une consigne durable. | référence | 2, « Les consignes » | le geste est au guide (2) |
| 36 | La question d'intention. | référence | 3, « Les demandes » | résumé au guide (4) |
| 37 | Des questions de cadrage. | référence | 3, « Les demandes » | résumé au guide (4) |
| 38 | Approuver ses propres changements protégés. | référence | 3, « Les fichiers protégés » ; 6, « Le hook de l'agent » | les trois gestes de l'humain sont au guide (5) |
| 39 | Ce que juge le hook de l'agent. | référence | 6, « Le hook de l'agent » |  |
| 40 | Le hook ne modélise pas tout bash : une écriture d'un… | référence | 6, « Le hook de l'agent » |  |
| 41 | Faire ce que l'agent ne peut pas faire. | référence | 6, « Le hook de l'agent » et « Les hooks git » | résumé au guide (4) |
| 42 | Commiter soi-même. | guide | 6 |  |
| 43 | Ce que jugent les hooks git. | référence | 6, « Les hooks git » |  |
| 44 | Mesurer ce qu'une session a coûté. | référence | 8, « Mesurer une session » | le geste est au guide (6) |
| 45 | Savoir s'il faut mettre à jour. | référence | 8, « Mettre à jour » | le geste est au guide (6) |
| 46 | Mettre à jour le socle. | référence | 8, « Mettre à jour » | les demandes de fichiers protégés : 3 |
| 47 | Le skill socle-update mène la mise à jour, du clone à… | référence | 8, « Mettre à jour » |  |
| 48 | (bloc) Mets à jour le socle de ce dépôt : clone son… | référence | 8, « Mettre à jour » |  |
| 49 | Signaler un défaut du socle. | référence | 8, « Signaler un défaut du socle » | le geste est au guide (6) |
| 50 | Remplacer l'adaptateur. | référence | 8, « Remplacer l'adaptateur » |  |
| 51 | Garder un nom privé hors du code. | référence | 9, « Garder un nom privé hors du code » | le geste est au guide (6) |
| 52 | Une copie publique pour la CI d'un projet privé. | référence | 9, « La copie publique du code » | le geste est au guide (6) |
| 53 | - Ce qui part : les fichiers que nomme la liste de la… | référence | 9, « La copie publique du code » |  |
| 54 | L'agent mène la mise en place ; trois gestes vous… | référence | 9, « La copie publique du code » |  |
| 55 | 1. Créer le dépôt public, vide, sans README :… | référence | 9, « La copie publique du code » |  |
| 56 | (bloc) python3 .socle/socle install --target .… | référence | 9, « La copie publique du code » |  |
| 57 | 3. Créer une clé, sur un ordinateur, que l'agent ne… | référence | 9, « La copie publique du code » |  |
| 58 | (bloc) ssh-keygen -t ed25519 -N "" -C "socle, copie… | référence | 9, « La copie publique du code » |  |
| 59 | Le contenu de socle-copie.pub se colle dans les clés… | référence | 9, « La copie publique du code » |  |
| 60 | Le premier push le vérifie : sans clé, ou avec une clé… | référence | 9, « La copie publique du code » |  |
| 61 | Chaque refus dit ce qu'il a vu et comment en sortir.… | guide | 7 |  |
| 62 | (table) Refus Signification Que faire --- --- ---… | guide | 7 | les précisions de quatre refus en référence, dont `prive.mode-retire` (6, « Les contrôles ») |
| 63 | .socle/policy.toml, modifiée par l'humain seul : | référence | 3, « La politique d'autonomie » |  |
| 64 | 1. Assouplir un garde-fou exige une demande validée ;… | référence | 3, « La politique d'autonomie » |  |
| 65 | (table) Pour l'humain --- --- help ce guide install… | guide | « Les commandes utiles » |  |
| 66 | Les autres commandes servent à l'agent et aux hooks ;… | référence | introduction ; 6, « Les contrôles » |  |
| 67 | .socle/guardrails.toml porte les seuils des contrôles… | référence | 7, « Les seuils » |  |
| 68 | La durée des étapes. | référence | 7, « La durée des étapes » |  |
| 69 | Quand la CI tourne. | référence | 7, « Quand la CI tourne » |  |
| 70 | L'auto-test en CI. | référence | 7, « L'auto-test en CI » |  |
| 71 | Un projet adopté | référence | 1, « Un projet adopté » |  |
| 72 | Un journal d'avant le socle. | référence | 1, « Un projet adopté » |  |
| 73 | Un sous-dossier travaillé par d'autres agents. | référence | 1, « Un projet adopté » |  |
| 74 | - un commit qui touche aussi un fichier du projet (la… | référence | 1, « Un projet adopté » |  |
| 75 | La section du socle d'AGENTS.md et les skills du socle… | référence | 10, « Pourquoi ces règles » |  |
| 76 | La section du socle d'`AGENTS.md`. | référence | 10, « Pourquoi ces règles » |  |
| 77 | Le skill `socle-batch`. | référence | 10, « Pourquoi ces règles » |  |
| 78 | Le skill `socle-resume`. | référence | 10, « Pourquoi ces règles » |  |
| 79 | Le skill `socle-request`. | référence | 10, « Pourquoi ces règles » |  |
| 80 | Le skill `socle-handoff`. | référence | 10, « Pourquoi ces règles » |  |

## Les fonctionnalités, sur la page d'accueil

L'inventaire du plan de B-0547, comparé aux commandes (`socle --help`), aux
sept skills du socle et aux titres du guide d'avant.

| Fonctionnalité | Où elle est dite |
| --- | --- |
| la mémoire et ses couches | page d'accueil, « Se souvenir » |
| les consignes | page d'accueil, « Se souvenir » |
| les demandes | page d'accueil, « Décider » |
| le backlog et la feuille de route | page d'accueil, « Avancer » |
| les lots, leur revue | page d'accueil, « Avancer » |
| la revue de cap | page d'accueil, « Vérifier » |
| l'enchaînement des sessions, manuel ou auto ; la reprise après une limite | page d'accueil, « Avancer » |
| le nom des sessions | page d'accueil, « Avancer » |
| la fusion par l'agent | page d'accueil, « Décider » |
| les skills du projet | page d'accueil, « Avancer » |
| les contrôles, la mutation, le cliquet | page d'accueil, « Vérifier » |
| les langages et leurs adaptateurs | page d'accueil, « Est-ce pour vous ? » et « S'adapter » |
| l'adoption d'un projet existant | page d'accueil, « S'adapter » |
| la mise à jour, les versions, l'envoi d'un défaut, la mesure de la consommation | page d'accueil, « S'entretenir » |
| les noms privés, la copie publique | page d'accueil, « Se souvenir » et « S'adapter » |
| le ménage des branches et les prototypes | page d'accueil, « S'entretenir » et « Avancer » |
| le français et l'anglais | page d'accueil, « S'adapter » |
