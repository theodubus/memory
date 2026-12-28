# La fabrication du socle

Ces documents s'adressent à qui fabrique le socle, pas à qui l'installe :
aucun n'est copié dans un projet. Pour comprendre l'outil et s'en servir,
[sa page d'accueil](../../engine/README.md),
[le guide d'utilisation](../../engine/socle/HELP.md) et
[le fonctionnement](../../engine/socle/HOW-IT-WORKS.md) suffisent.

## D'où vient le socle

Le socle est né d'un projet d'échecs de Théo, `theodubus/chess` : un moteur
en Rust entretenu par un agent de code pendant des semaines. Pour qu'il
tienne, Théo y avait écrit à la main ses garde-fous : un `CLAUDE.md` de plus
de cent mille octets relu à chaque session, un carnet de bord, des scripts
de vérification et leurs auto-tests, des plafonds de mutation. Ils
marchaient, mais rien n'en était réutilisable, et l'agent passait une part
de chaque session à relire ce qu'il aurait dû pouvoir calculer.

Le [cadrage](../../memory/archives/cadrage-2026-10-10.md) a fixé le but : en
faire un outil générique, qui ne connaît ni le langage ni l'agent, et dont
chaque garde-fou a été vu échouer. Ce qui était générique dans chess a été
repris et généralisé ; ce qui lui était propre est resté là-bas. Le socle a
ensuite été éprouvé sur une copie de chess, puis sur des projets jetables
de huit langages. Les échecs ne sont plus que l'histoire : rien de ce
qu'un projet reçoit n'en parle.

## Les documents

| Document | Ce qu'il dit |
| --- | --- |
| [L'architecture](architecture.md) | où chaque exigence du cadrage est appliquée, module par module, et ce qui ne l'est pas encore |
| [Le banc d'évaluation](banc.md) | comment un agent réel est mis à l'épreuve sur des scénarios propices aux fautes, et quel étage attrape quoi |
| [Les adaptateurs](adaptateurs.md) | comment chaque adaptateur maintenu a été éprouvé, et ce que ces essais ont corrigé |
| [Le parcours de l'utilisateur](parcours.md) | ce que l'humain tape, lit et décide, relevé de l'installation à l'usage courant, et ce qui l'a simplifié |
| [La consommation d'une session qui orchestre](consommation.md) | ce que pèsent, sur les limites d'usage, la conversation principale, les sous-agents, les reprises après une pause et ce que le socle injecte (B-0173) |
| [Où est passé chaque paragraphe du guide](releve-du-guide.md) | la place, dans les quatre documents du 28 décembre, de chaque paragraphe de l'ancien guide (T-0418) |
| [La passe de recul](recul.md) | un relevé de tout le code et du fonctionnement : constats et propositions |
| [Ce qui rattrape, hors du hook, un push forcé et une suppression](garanties-hors-du-hook.md) | le relevé des couches qui ne lisent pas le shell : la protection de la branche par défaut, le hook de fin de tour de l'environnement cloud, son conteneur, et ce qui reste sans garantie (B-0262) |
| [Où doit vivre la mémoire privée d'un projet](memoire-privee-voies.md) | sept façons d'avoir une CI gratuite sans publier la mémoire, comparées sur les mêmes critères, avec leurs sources (T-0376) |
| [La copie publique du code](copie-publique-specification.md) | comment un projet privé fait tourner sa CI dans une copie publique de son seul code : ce qui part, le retour du résultat, le modèle de menace (B-0518) |
| [Les allégements du 18 novembre](allegements.md) | cinq propositions pour que le coût d'un lot suive sa taille, mesurées sur L-0016 et validées par Théo |
| [L'inventaire de chess](inventaire-chess.md) | ce que le projet d'échecs contenait de générique, et ce que chaque pièce est devenue |
| [L'essai sur une copie de chess](essai-chess.md) | la première mesure hors de ce dépôt : le socle installé en adoption, cinq tâches d'un agent |
| [Le matériel de l'essai sur chess](chess/README.md) | l'adaptateur et les plafonds de mutation préparés pour chess |

Les rapports des bancs sont dans `bench/reports/`. La mémoire de ce dépôt,
dans `memory/`, dit le reste : pourquoi chaque chose est ainsi (le journal),
ce qui a été décidé (les décisions), ce qui reste à faire (le backlog).

## Le travail dans ce dépôt

Ce dépôt est en mode amont : il fabrique le moteur qu'il utilise, et ce
moteur n'y est pas figé par une empreinte. Comment y travailler, et les
règles qui lui sont propres (un contrôle nouveau a son défaut injecté, la
bibliothèque standard seule) : [AGENTS.md](../../AGENTS.md).

```sh
python3 .socle/socle verify --fast       # compilation, tests, contrôles
python3 .socle/socle ci                  # tout, dont l'auto-test
python3 bench/bench.py --agent simule    # le banc, sur un agent simulé
python3 bench/adapters.py                # les adaptateurs, sur leurs vrais outils
```
