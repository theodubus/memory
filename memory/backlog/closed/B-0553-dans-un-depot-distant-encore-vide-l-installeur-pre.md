<!-- socle: couche=backlog zone=publique -->
# B-0553 — Dans un dépôt distant encore vide, l'installeur prend la branche de travail de l'agent pour la branche par défaut, et la pull request qu'il fait ouvrir est impossible

> statut : fait · origine : J-2026-12-29-A · priorité : haute · lu : backlog@be10455c · ref : ce commit

Vu à l'installation de 3D-chess en 0.7.0 (issue 240, 3D-chess-B-0006), en session cloud, sur un dépôt GitHub sans aucun commit. Rejoué ici : une origine nue
et vide, la branche `claude/essai`, et l'installeur écrit « au push sur `claude/essai`, la branche par défaut » dans la CI. La règle vient d'ADR-0190 : un
dépôt sans commit prend sa branche courante, « qui sera la première poussée ». Elle vaut pour un humain dans son terminal, pas pour un agent sur sa branche
de travail.

La pull request que le prompt demande n'a alors pas de base. L'agent ne peut pas en créer une : un push sur `main` lui est refusé. Le projet a dû s'arrêter,
faire créer `main` par l'humain, puis relancer l'installeur pour corriger un fichier protégé.

## Spécification

1. Quand une origine existe, répond et n'a aucune branche, et que la branche courante n'est ni `main` ni `master`, l'installeur refuse avant d'écrire quoi que
   ce soit, code 2. Le refus dit le geste : que l'humain crée `main` sur GitHub, par un premier fichier (le cadrage, un `README`), puis repartir d'elle.
2. Sans origine, ou quand elle ne répond pas, rien ne change : un dépôt local sans commit prend toujours sa première branche.
3. La page d'accueil et le guide disent, à l'installation, qu'un dépôt vide reçoit d'abord un premier commit sur `main`, et qu'un dépôt sans code nomme son
   langage (`--adapter`) : Théo a posé la question dans la nuit du 28 au 29 décembre, et aucun texte n'y répond.

## Satisfait quand

- [x] un projet dont le dépôt GitHub est vide s'installe du premier coup, ou sait avant toute écriture ce que l'humain doit y créer
- [x] la page d'accueil dit comment installer le socle dans un dépôt qui n'a qu'un cadrage
