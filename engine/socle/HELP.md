# Le socle : guide d'utilisation

Ce qu'il y a à faire, et à dire à l'agent, dans un projet équipé du socle.
Ce guide s'affiche aussi par `python3 .socle/socle help`. Comment l'outil
fonctionne, et jusqu'où s'y fier : [le fonctionnement](HOW-IT-WORKS.md). Le
détail d'une règle, d'un réglage ou d'un cas rare : [la
référence](REFERENCE.md).

Presque tout se fait en parlant à l'agent. Les commandes citées se lancent à
la racine du projet ; sans terminal, en session cloud, l'agent les lance.

| Pour | Voir |
| --- | --- |
| équiper le projet | [1. Démarrer](#1-démarrer) |
| faire avancer le projet | [2. Confier du travail](#2-confier-du-travail) |
| savoir ce qui est fait et ce qui vient | [3. Savoir où en est le projet](#3-savoir-où-en-est-le-projet) |
| trancher ce que l'agent demande | [4. Répondre à l'agent](#4-répondre-à-lagent) |
| lui laisser plus, ou moins, de latitude | [5. Régler ce qu'il fait seul](#5-régler-ce-quil-fait-seul) |
| les gestes de temps en temps | [6. Entretenir](#6-entretenir) |
| un contrôle échoue | [7. Quand un contrôle refuse](#7-quand-un-contrôle-refuse) |

## 1. Démarrer

L'installation elle-même est sur
[la page d'accueil](https://github.com/theodubus/socle). Juste après, une
seule fois :

1. Décrire le projet. `python3 .socle/socle init --brief <document>
   --repo` archive un document de cadrage et relève ce que le dépôt contient
   déjà. Sans document, `--repo` seul ; dans un dépôt vide, sans option.
2. Donner à l'agent ses outils de test (pytest, par exemple), que
   l'installeur cite avec leurs commandes. En session cloud, le socle les
   installe seul à chaque session suivante.
3. Commiter et pousser, puis fusionner la pull request de l'installation.
4. Protéger la branche par défaut sur GitHub (réglages du dépôt,
   « Rules »). Exiger la CI « Socle — verify, contrôles, auto-test » avant
   toute fusion : sans cela, une CI rouge n'empêche pas de fusionner. Cocher
   aussi « Block force pushes » et « Restrict deletions ». Dans les réglages
   généraux, « Automatically delete head branches » efface seule une branche
   fusionnée.
5. Ouvrir une session neuve. L'agent y donne le lien des questions de
   départ : le but du projet, sa confidentialité, l'autonomie de l'agent.
   Répondre `valider` accepte toutes les réponses proposées ; sinon, une
   réponse par question.

Un projet qui a déjà du code s'installe avec `--adoption` : ses défauts
d'avant sont notés et tolérés, seuls les nouveaux échouent. Un projet en
plusieurs langages, un journal à reprendre, un dossier que d'autres agents
travaillent : [la référence](REFERENCE.md#1-installer-et-initialiser).

## 2. Confier du travail

Le travail se demande comme d'habitude. L'agent sait déjà où en est le
projet : inutile de le lui rappeler.

| Ce que vous écrivez | Ce qui se passe |
| --- | --- |
| « ajoute l'export en PDF » | L'agent pose, s'il le faut, une question sur ce que vous voulez obtenir, puis fait le travail et vous en rend compte. |
| « écris la spécification de l'export » | Il l'écrit dans la documentation du projet et vous la soumet. |
| « continue » ou « reprends » | Il reprend là où la session d'avant s'est arrêtée. |
| « fais d'abord l'export » | Il note la priorité, et ne la change plus de lui-même. |
| « désormais, les messages de commit en anglais » | Il l'écrit dans les consignes, mot pour mot : chaque session la recevra. |
| « pour cette session, ne touche pas à l'interface » | Il le tient jusqu'à la fin de la session, pas au-delà. |
| « arrête » | Il s'arrête, et ne programme rien ensuite. |

**Le vocabulaire du travail.** Le backlog a quatre formes d'entrée. Un
**besoin** (`B-`) est un défaut à corriger ou une fonction à ajouter ; une
**tâche** (`T-`), un livrable qui sert un besoin ; un **lot** (`L-`), les
tâches menées et relues ensemble ; un **jalon** (`JA-`), les besoins qui
servent un même but. L'agent les crée et les clôt ; vous n'avez qu'à dire ce
que vous voulez.

**Le rythme.** Tant que rien n'attend votre décision, l'agent enchaîne. Il
annonce chaque lot avant de s'y mettre : un message suffit pour l'arrêter ou
le réorienter. Il livre sur une seule pull request ouverte, que vous
fusionnez quand vous voulez, une fois sa CI verte.

**Le récap.** Chaque intervention se termine par deux lignes. « Pour toi : »
dit ce qui vous revient, chaque point compréhensible seul, ou « rien ».
« Ensuite : » dit ce que l'agent fera et ce qu'il attend.

**Un essai à jeter.** « Fais un prototype » le met sur une branche `proto/…`,
que la CI ne juge pas et que rien n'oblige à garder.

## 3. Savoir où en est le projet

**Demander « la suite »** à l'agent donne la feuille de route : ce qui se
fait, les étapes qui viennent, ce qui vous revient. Elle se calcule depuis le
backlog à chaque lecture ; personne ne la tient à jour. L'agent la donne
aussi de lui-même à la fin de chaque lot. Par exemple, les identifiants
écrits ici `X-NNNN` :

```text
La suite de Fou — 27 novembre

Maintenant
 ▶ Finir l'adoption du socle (L-NNNN)
   besoin : L'adoption du socle (B-NNNN)
     reste : Passer CLAUDE.md dans
             AGENTS.md (T-NNNN)

Ensuite
1. [1/4] Embarquer le réseau N10 (JA-NNNN)
         ✓ 1 besoin clos
         · Mesurer N10 contre N8 (B-NNNN)
         · Embarquer N10 dans le
           binaire (B-NNNN)
         · Situer le moteur sur la liste
           CCRL (B-NNNN)
2. [0/3] Régler la recherche par SPSA (JA-NNNN)
3. [0/2] Accélérer la recherche (JA-NNNN)
4. [0/3] Nouvelle architecture de
         réseau (JA-NNNN)

Pour toi : Copier les données d'entraînement sur
           un disque dur (B-NNNN)
En réserve : 12 besoins, dont 2 prioritaires
```

`[1/4]` : un besoin clos sur les quatre de l'étape. ▶ se fait, ✓ est fait,
· viendra. La réserve garde les besoins qui n'ont pas encore leur étape.

La suite entière, d'un coup d'œil, se lit dans un terminal par
`python3 .socle/socle roadmap`, et sur la page de chaque exécution de la CI.
Avec `--format markdown`, le même texte vient dans un bloc de code, celui de
la conversation.

**Demander une raison.** « Pourquoi a-t-on choisi SQLite ? » : l'agent la
retrouve dans les décisions ou le journal. Tout se lit aussi sans lui, dans
`memory/` : les faits (`canonical.md`), les consignes (`directives.md`), les
décisions, le journal, le backlog.

**Lire l'état complet** : `python3 .socle/socle state`, le commit, la CI, le
prochain lot, les tâches prêtes, les besoins à découper ou à fermer, ce qui
vous attend.

**Lire le nom d'une session.** En session cloud, il commence par ce qu'il y a
à y faire : ⏳ programmée, ▶️ au travail, ✋ vous attend, ✅ terminée.

## 4. Répondre à l'agent

L'agent décide seul de ce qui est réversible. Le reste vous arrive sous l'une
de ces formes ; dans tous les cas, la réponse se donne dans la conversation,
et l'agent la consigne mot pour mot.

**Une demande.** Une décision coûteuse à défaire, un test à supprimer ou à
changer, un seuil à relâcher. L'agent en donne le lien : elle se lit seule,
même après des semaines, et finit par les réponses possibles.

| Réponse | Effet |
| --- | --- |
| `valider` | la recommandation s'applique ; c'est la seule réponse qui autorise l'agent à faire ce que la demande nomme |
| `refuser` | rien ne change |
| `contexte-insuffisant` | l'agent la réécrit ; à choisir dès qu'elle ne se comprend pas |
| une option, si la demande en propose | l'option choisie s'applique |

Un commentaire peut toujours l'accompagner : « valider, mais commence par
l'export ». Sans réponse, rien ne se fait, et l'agent travaille sur autre
chose.

**La question d'intention.** Avant un travail dont la forme n'est pas
tranchée, quelques lignes : le besoin tel que l'agent l'a compris, le choix
qui reste, sa recommandation. Une phrase y répond.

**Des questions de cadrage.** Plusieurs questions ouvertes, quand l'intention
manque sur plusieurs points, chacune avec l'hypothèse de l'agent. Répondre
librement, ou `valider` les hypothèses. « Pose-moi tes questions sur ce
besoin » les provoque.

**Les suggestions d'une revue de cap.** Tous les cinq lots, un relecteur neuf
juge si l'effort va vers le but du projet, et rend au plus trois suggestions,
preuves à l'appui. Dire de chacune si elle est retenue ou écartée : rien
n'entre au backlog sans cela. « Fais une revue de cap » en demande une à tout
moment.

**Une action que lui n'a pas le droit de faire** : publier, régler un
service, supprimer une branche distante. Elle est sous « Pour toi », avec son
lien ou sa commande, et y reste jusqu'à ce qu'elle soit faite.

**Répondre plus tard, ou ailleurs.** Dans une session neuve, écrire
« reprends », puis la réponse : l'agent retrouve la question.

## 5. Régler ce qu'il fait seul

### L'enchaînement des sessions

En session cloud, l'agent crée lui-même la session suivante quand la sienne
devient lourde, et la programme à l'heure où les limites d'usage le
permettent. Il s'arrête au bout de deux lots sans message de votre part, ou
dès qu'une décision vous revient.

| Ce que vous écrivez | Effet |
| --- | --- |
| « passe au prompt à copier » | l'agent ne programme plus rien : il range, et c'est vous qui ouvrez la session suivante, où vous écrivez « reprends » ; utile avec plusieurs comptes |
| « reprends la session programmée » | retour au réglage de départ |
| « manuel » ou « auto » | l'autre mode, pour cette fois seulement |
| « pas avant 21 h » | la session suivante part à cette heure |
| « arrête » | rien n'est programmé |

### La fusion par l'agent

Par défaut, vous fusionnez. Pour que l'agent fusionne ses propres pull
requests, une fois leur CI verte, décommenter la ligne `tools` de la section
`[irreversible]` dans `.socle/policy.toml`, puis approuver ce changement
(ci-dessous). Retirer la ligne vous rend la fusion. Ses conditions :
[la référence](REFERENCE.md#livrer-et-fusionner).

### Les autres réglages

| Pour | Quoi |
| --- | --- |
| une pull request par tâche, au lieu d'une seule | le dire à l'agent |
| espacer ou rapprocher les revues de cap (tous les cinq lots) | `[direction_review] every_batches` dans `.socle/guardrails.toml` |
| laisser les sessions programmées remplir plus, ou moins, de la semaine | `[handoff] week_ceiling` dans `.socle/policy.toml` |
| garder la suppression des branches | `prune_branches = false` dans `.socle/policy.toml` |

Rendre un seuil plus strict est libre ; le relâcher demande votre accord. La
politique, elle, n'est écrite que par vous.

### Approuver un changement protégé

La politique, les hooks, la CI et l'adaptateur sont protégés : sans votre
accord, un commit qui les change est refusé.

- **C'est vous qui les changez**, dans un terminal :
  `python3 .socle/socle approve --text "<raison>"`, puis commiter.
- **C'est vous, depuis l'éditeur de GitHub** : commiter sur une branche à
  vous, puis donner son nom à l'agent, qui pose la demande à valider.
- **C'est l'agent**, pour une mise à jour par exemple : il pose une demande
  qui nomme chaque fichier, à lire dans la pull request.

### Faire écrire un skill

« Fais un skill de la publication d'une version » : l'agent écrit la
procédure dans `.claude/skills/`, et la suivra chaque fois qu'elle s'applique.
Il en écrit aussi de lui-même, quand il refait une procédure pour la deuxième
fois.

## 6. Entretenir

**Mettre à jour.** Quand une version vaut la peine, l'agent le dit à chaque
récap, juste avant « Pour toi : ». Écrire « mets à jour le socle » suffit : il
installe la version, applique ce que demandent ses notes, et pose une demande
pour les fichiers protégés. Rien du projet n'est écrasé. « Pas cette version »
l'écarte : il n'en reparle qu'à la suivante.

**Signaler un défaut du socle.** Un refus infondé, une étape fausse : le dire
à l'agent, qui le note de toute façon dès qu'il le voit. Il donne ensuite un
lien vers une issue déjà remplie. La relire, elle est publique, et l'envoyer.
Vous n'avez pas à le lui dire : ce dépôt marque chaque défaut reçu.

**Garder un nom privé.** Dans un dépôt privé dont le code peut devenir
public, « le nom du client ne doit apparaître nulle part » : l'agent
l'inscrit dans une liste, et tout fichier qui le contiendrait est refusé.
Retirer un nom de la liste vous revient.

**Faire tourner la CI d'un projet privé sans payer.** Si le code peut être lu
par tous, ses tests peuvent tourner dans une copie publique, la mémoire
restant privée. « Mets en place la copie publique du code » : l'agent guide
les trois gestes qui vous reviennent. Ce qui part, ce qui reste :
[la référence](REFERENCE.md#la-copie-publique-du-code).

**Mesurer ce qu'une session a coûté.** Quand une session de Claude Code a
vidé ses limites d'usage plus vite que prévu, ou avant de changer la façon de
mener un lot : `python3 .socle/socle consumption` lit les transcriptions de
Claude Code et dit ce qui a coûté.

**Commiter soi-même.** Les mêmes contrôles s'appliquent : une fonction
publique ajoutée est nommée par un test, ou dispensée dans le message du
commit (`Dispense-test: f — <raison>`) ; un correctif apporte un test qui
échoue sur le commit d'avant.

## 7. Quand un contrôle refuse

Chaque refus dit ce qu'il a vu et comment en sortir. La plupart s'adressent à
l'agent, qui corrige seul. Après trois tentatives, il s'arrête et vous le
dit. Ceux qui peuvent vous revenir :

| Refus | Signification | Que faire |
| --- | --- | --- |
| `protege.fichiers` | un fichier protégé a changé sans validation | de vous : `socle approve` ; de l'agent : valider sa demande, ou la refuser |
| `cliquet.garde-fous` | un seuil a été relâché | le rétablir, ou valider une demande qui le cite |
| `tests.attendus` | une valeur attendue a changé, ou un test a disparu | valider une demande qui nomme le test, ou rétablir |
| `tests.code-teste` | une fonction publique n'a pas de test | écrire le test, ou `Dispense-test:` dans le commit |
| `tests.regression` | un correctif n'a pas de test qui le prouve | pas encore poussé, l'agent refait le commit ; déjà poussé, valider une demande qui nomme le commit |
| `docs.correspondance` | du code a changé sans sa documentation | la mettre à jour, ou `Dispense-doc:` dans le commit |
| `mutation.vivante` | le balayage hebdomadaire ne tourne plus | le réactiver dans l'onglet Actions de GitHub |
| `prive.fuites` | un nom privé est entré dans un fichier qui peut devenir public | l'agent reformule ; vous seul retirez un nom de la liste |
| `copie.perimetre`, `copie.fuites`, `copie.envoi` | rien n'est parti dans la copie publique | l'agent corrige le fichier ; la liste, votre accord et la clé vous reviennent |
| `prive.mode-retire` | le projet garde une mémoire privée d'une version d'avant, que le socle ne lit plus | choisir avec l'agent : la garder en restant à la version 0.3.2, ou s'en passer |

Un refus qui paraît infondé se dit à l'agent : il ne le contourne pas, il
note le défaut (« Signaler un défaut du socle »).

**Si l'agent ne semble pas connaître le projet**, la session a sans doute
démarré hors de la racine du dépôt, ou avec un second dépôt : ses hooks ne
sont pas chargés. Ouvrir une session sur le dépôt seul.

## Les commandes utiles

| Commande | Effet |
| --- | --- |
| `help` | ce guide |
| `state` | l'état du projet |
| `roadmap` | la suite du projet : maintenant, les étapes qui suivent, ce qui vous revient |
| `answer`, `decision` | répondre à une demande, consigner une décision, depuis un terminal |
| `approve` | approuver ses propres changements protégés |
| `verify --fast` | lancer les contrôles et les tests rapides |
| `consumption` | ce qu'une session de Claude Code a coûté |
| `install`, `init` | installer ou mettre à jour le socle, décrire le projet |

`python3 .socle/socle --help` les liste toutes.
