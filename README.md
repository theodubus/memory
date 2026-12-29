# memory — l'atelier du socle

Ce dépôt fabrique le **socle** : mémoire et garde-fous pour les agents de
code qui entretiennent un projet dans la durée. Ce qu'il est, comment il
fonctionne et comment l'installer : [sa page d'accueil](engine/README.md),
publiée comme README du dépôt public
[theodubus/socle](https://github.com/theodubus/socle).

## Les deux parts du dépôt

**Le produit**, `engine/socle/`, est la seule partie copiée dans un projet ;
le workflow `distribution.yml` le publie, avec sa page d'accueil et sous
licence MIT, dans le dépôt public à chaque fusion sur `main` qui change son
numéro de version. **L'atelier**
est tout le reste : les tests (`tests/`), les bancs (`bench/`), la
documentation de fabrication (`docs/fabrication/`) et la mémoire
(`memory/`). Ce dépôt est lui-même équipé du socle, en mode amont : sa
mémoire est l'historique de la fabrication.

## État

L'atelier fabrique la version <!-- valeur:version -->0.7.1<!-- /valeur -->,
en développement. Où en est le travail se calcule :
`python3 .socle/socle state`.

## Documentation

| Document | Portée |
| --- | --- |
| [La page d'accueil du socle](engine/README.md) | ce qu'est le socle, son fonctionnement, son installation : le README du dépôt public |
| [Le guide d'utilisation](engine/socle/HELP.md) | l'usage d'un projet équipé : que faire, et que dire à l'agent |
| [Le fonctionnement](engine/socle/HOW-IT-WORKS.md) | comment le socle tient un projet, et jusqu'où s'y fier |
| [La référence](engine/socle/REFERENCE.md) | chaque règle, chaque réglage, chaque cas rare |
| [Le format de la mémoire](engine/socle/FORMAT.md) | la spécification de la mémoire |
| [Les notes de version](engine/socle/CHANGES.md) | ce que chaque changement du socle change pour un projet installé, et ce que son agent doit en faire |
| [L'atelier](docs/fabrication/README.md) | la fabrication : architecture, bancs, relevés |
| [Les instructions de ce dépôt](AGENTS.md) | comment l'agent y travaille, et les commandes de l'atelier |
