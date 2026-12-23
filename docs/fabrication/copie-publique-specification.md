# La copie publique du code : spécification

Spécification de B-0518, sur le choix de Théo (D-0366) : un projet privé garde
son dépôt, sa mémoire et son travail, et fait tourner sa CI sans plafond dans un
dépôt public qui ne reçoit que son code. L'étude qui a départagé les voies :
`docs/fabrication/memoire-privee-voies.md` (ses faits E1 à E15 sont cités ici).

## Ce que voit chacun

- **L'humain** travaille comme avant, dans le dépôt privé. Il a fait trois gestes,
  une fois : créer le dépôt public, vide ; créer une clé et la coller aux deux
  endroits ; écrire dans la politique ce qui a le droit de partir.
- **L'agent** pousse comme avant. Pour savoir si la CI est verte, il lance une
  commande du socle, qui attend et rend le verdict des deux moitiés, et la fin du
  journal d'un échec.
- **Un inconnu** voit, dans la copie, le dernier état du code et le journal des
  tests. Aucun historique, aucun message, aucun nom de branche.

## Les deux moitiés de la CI

| | Dépôt privé | Copie publique |
| --- | --- | --- |
| Ce qui tourne | tous les contrôles du socle, `tests.regression` compris, puis la copie | les étapes de l'adaptateur (format, compilation, tests), et l'auto-test du socle quand le moteur a changé |
| Pourquoi là | ils lisent la mémoire, l'historique et les messages de commit | c'est ce qui dure, et rien de cela ne lui sert |
| Durée mesurée ici | 33 secondes de contrôles, 6 de préparation (J-2026-12-23-AC) | 21 minutes |
| Prix | une à deux minutes privées par push | aucun |

- **Un seul travail** dans le dépôt privé, contrôles et copie ensemble : GitHub
  arrondit chaque travail à la minute du dessus (E6).
- **Au push seulement**, pas aussi à la pull request : les deux événements
  feraient payer chaque push deux fois.
- **`tests.regression` reste en privé.** Il compare au commit parent et lit les
  demandes : il lui faut l'historique et la mémoire. Il ne lance, pour un commit de
  correctif, que les tests que ce commit touche. Si un projet y perd trop de
  minutes, cela se verra à la mesure, et se rouvrira.
- **Le balayage de mutation** est hors de ce besoin : trop long pour les minutes
  privées, il ne se pose pas dans un projet à copie, et l'état le dit.

## La copie

1. **Ce qui part** est une liste de motifs dans la politique, que l'humain seul
   écrit : `[public_copy] repo = "<propriétaire>/<dépôt>"` et `paths = […]`. Sans
   section, rien ne change pour un projet. L'agent propose la liste, l'humain la
   pose.
2. **Ce qui ne part jamais**, même couvert par un motif : la mémoire
   (`memory/`), les instructions de l'agent (`AGENTS.md`, `CLAUDE.md`,
   `.claude/`), la politique, les fichiers privés de `.socle/`, et tout workflow
   du dépôt privé. Un motif qui les couvre est refusé par un contrôle, pas ignoré.
3. **Ce qui s'ajoute** : le moteur et l'adaptateur, dont la copie a besoin pour
   lancer les étapes, et un seul workflow, que le moteur écrit.
4. **Un commit sans parent**, d'auteur et de message fixes, sur la branche
   `ci/<commit privé>`. L'empreinte d'un commit privé ne dit rien à qui n'a pas le
   dépôt ; un nom de branche, si. Un push de la branche par défaut remplace aussi
   celle de la copie.
5. **Le contrôle des fuites** passe sur l'arbre exact qui part, avant le push :
   la liste des termes privés quand le projet en a une, et une clé ou un jeton
   reconnaissable. Une fuite arrête la copie et fait échouer la CI.

## Le retour du résultat

Le workflow de la copie écrit son verdict et la fin de son journal sur une branche
`resultat/<commit privé>` de la copie, puis supprime `ci/<commit privé>`. Il le
fait avec le jeton que GitHub donne à toute exécution, limité à la copie : **aucun
secret n'est posé dans le dépôt public**.

La session le lit par git, pas par l'API, que GitHub refuse à une session pour un
dépôt qui ne lui est pas attaché (E2). Un dépôt public se clone sans cela : c'est
déjà ce que fait la mise à jour du socle dans chaque projet.

`socle public-copy result [<commit>] [--wait]` rend :

- **verte** ou **rouge**, avec la fin du journal et le lien de l'exécution ;
- **en cours**, tant que la copie a la branche `ci/<commit>` ;
- **pas partie**, quand le dépôt privé n'a pas lancé son travail : les minutes du
  mois sont sans doute épuisées, la commande le dit, avec la date de leur retour
  (le premier du mois, 0 h UTC), et n'attend pas.

L'état du démarrage et le skill `socle-batch` lisent les deux moitiés par elle : une
moitié seule verte n'est pas une CI verte.

**Ce qui change pour l'humain** : la page de la pull request privée ne montre que la
première moitié. Y faire paraître la seconde demanderait un jeton de GitHub, posé
dans le dépôt public, qui a le droit d'écrire un statut dans le dépôt privé, et que
l'humain refait à son échéance. Théo n'en veut pas : il ne regarde pas ces pages
(D-0370).

## Modèle de menace

Ce que la porte arrête :

- **la mémoire publiée par erreur** : le chemin est exclu dans le moteur, quel que
  soit le motif, et un motif qui le couvre est refusé ;
- **un dossier nouveau** : il ne part pas, la liste dit ce qui part et tout le reste
  reste ;
- **la liste élargie par l'agent** : elle est dans la politique, que l'humain seul
  change ;
- **ce que disent les commits** : ni message, ni auteur, ni branche, ni historique ;
- **un inconnu qui propose du code à la copie** : son workflow ne part que d'un push
  sur `ci/**`, que seule la clé permet, et la copie n'a aucun secret à prendre.

Ce qu'elle laisse passer, et que l'humain accepte en choisissant cette voie :

- **un contenu privé écrit dans un fichier de code** d'un dossier qui part : le
  contrôle ne reconnaît que des termes déclarés et des formes de secret. Avant
  chaque push, le hook dit les fichiers qui partiraient pour la première fois ;
- **ce qu'un test imprime**, dans un journal que tout compte GitHub lit (E9) ;
- **une fuite déjà partie** : supprimer la copie ne rattrape pas ce qui a été lu.

La clé privée vit dans les secrets du dépôt privé. Elle n'ouvre que la copie, en
écriture : volée, elle permet d'y mettre un autre code, pas de lire le projet.

## Les gestes de l'humain

L'agent les donne un par un, avec leur lien, et vérifie chacun avant le suivant :

1. créer le dépôt public, vide, sans README ;
2. créer la clé (`ssh-keygen`, sur un ordinateur), coller la moitié publique dans la
   copie, droit d'écriture coché, et la moitié privée dans les secrets du dépôt
   privé ;
3. valider la section `[public_copy]` de la politique, la liste relue.

## Ce qui reste supposé

- Qu'une clé de déploiement pousse un fichier de workflow. La limite connue de
  GitHub vise les jetons et les applications, pas les clés ; sa documentation donne à
  une clé en écriture les droits d'un collaborateur. Aucune page ne le dit mot pour
  mot. Le premier push le montrera ; sinon, un jeton limité à la copie remplace la clé.
- Que les conditions d'Actions admettent cet usage : elles réservent la CI d'un dépôt
  au projet qu'il porte, et la copie porte le code qu'elle teste (E8).
- Le nombre de push d'Alarme.

## Les tâches

1. La copie : la section de la politique, l'arbre qui part, ses exclusions et ses
   fuites, avec leurs défauts injectés.
2. La CI en deux moitiés : `socle ci` sait n'en jouer qu'une, l'installeur pose les
   deux workflows quand la politique nomme une copie.
3. Le retour : le verdict sur sa branche, `socle public-copy result`, l'état et
   `socle-batch` qui s'en servent.
4. Le guide, les gestes donnés un par un, puis l'essai sur Alarme.
