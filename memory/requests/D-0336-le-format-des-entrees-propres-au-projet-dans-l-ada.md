<!-- socle: couche=demandes zone=publique -->
# D-0336 — Le format des entrées propres au projet dans l'adaptateur, pour la revue de cap (T-0327)

> date : 2026-12-21

## Décision demandée

Valider le format par lequel l'adaptateur d'un projet déclare ses entrées propres à la revue de cap, tel que la spécification le décrit, avant que son code ne s'écrive.

## Contexte

**Le projet.** Le socle est l'outil que fabrique ce dépôt : un projet l'installe pour que ses agents de code travaillent avec une mémoire, des tests et des règles vérifiées. Chess, un moteur d'échecs, est son premier projet pilote.

**Le chantier.** La revue de cap fait juger, tous les cinq lots, par un relecteur sans contexte, si l'effort d'un projet va vers son but écrit : il reçoit un dossier, que la commande `socle direction` imprime, et rend au plus trois suggestions. Le 20 décembre, tu as validé qu'elle entre au produit en deux temps : d'abord la version générique, livrée le 21 décembre (pull request 182), dont le dossier ne porte que ce qui se calcule pour tout projet, le mouvement du backlog ; ensuite les entrées propres au projet, comme la trajectoire de l'Elo chez chess, que fournirait son adaptateur. Ceci est le second temps.

**La question.** Le moyen de déclarer ces entrées est un format que d'autres parties lisent : les projets l'écriront dans leur adaptateur, et le changer ensuite leur ferait réécrire ce qu'ils y ont mis. Il se valide donc avant le code.

L'adaptateur est le fichier `.socle/adapter.toml` du projet, qui apprend au socle les gestes propres à son langage, lancer ses tests par exemple ; il est protégé, seul l'humain le modifie. Le format proposé y ajoute une table par entrée, ici un exemple :

```toml
[[direction_review.inputs]]
title = "La trajectoire de l'Elo"
about = "L'Elo du moteur à chaque mesure, contre la même référence ; le but écrit : 2200"
command = "python3 tools/elo.py --history"
```

`title` nomme l'entrée ; `about` dit au relecteur ce qu'elle mesure et comment la lire contre le but ; puis l'un des deux : `command`, une commande lancée à la racine du projet quand le dossier s'imprime, dont la sortie entre au dossier (4 000 octets au plus, 60 secondes de délai par défaut, réglable par `timeout`) ; ou `path`, un fichier ou un dossier que le relecteur lit lui-même. La commande lit des mesures déjà faites, elle n'en refait pas. Son échec paraît au dossier sans l'empêcher. Un projet qui ne déclare rien reçoit le dossier d'aujourd'hui, inchangé. Une copie de l'adaptateur qui ajoute des entrées n'est plus rafraîchie d'office aux mises à jour du socle, comme celle qui ajoute aujourd'hui une étape de vérification.

## Éléments cités

- B-0466@ca9a355b — le besoin : la revue de cap dans le produit, sur une part calculée et les entrées propres au projet.
- T-0327@00f2fa4d — la tâche de ce second temps : la spécification, puis le code et ses tests.
- D-0323@f86da1f7 — ta décision du 20 décembre : la version générique d'abord, les entrées propres au projet ensuite.

## Où regarder

- La spécification, section « Les entrées propres au projet » : https://github.com/theodubus/memory/blob/ad69927201a1ea8894c21ce95079758e1330c60a/docs/fabrication/revue-de-cap-specification.md#les-entrées-propres-au-projet — vérifier que le format, ce que le dossier en montre et ce qui reste hors de lui (aucun contrôle nouveau, aucun adaptateur maintenu qui en déclare) te conviennent.

## Options

- **Le format proposé, dans l'adaptateur.** Effort : le code et ses tests dans ce lot, une session. Risque faible : la commande vient d'un fichier que seul l'humain écrit, comme celle des tests. Réversible tant qu'aucun projet ne l'emploie, coûteux ensuite.
- **Des chemins seulement, sans commande.** Effort moindre, et aucune commande nouvelle ne se lance. Mais le relecteur lit des fichiers bruts, et un projet dont les mesures sont à agréger (les parties de chess) doit tenir à la main un fichier de synthèse à jour. Réversible de même : une commande s'ajouterait plus tard sans rien casser.
- **Un fichier à part, hors de l'adaptateur** (un direction.toml du dossier du socle, protégé lui aussi). L'adaptateur resterait rafraîchi d'office aux mises à jour ; mais c'est un fichier protégé de plus, que l'installeur, la mise à jour et les contrôles devraient connaître, soit un effort double, et un écart à ta décision du 20 décembre, qui nommait l'adaptateur.

## Conséquences

- Si tu valides : le code se fait dans ce lot (le dossier, le contrat des adaptateurs, le guide, le skill de la revue de cap et la note de version), puis la pull request se fusionne ; chess pourra déclarer sa trajectoire d'Elo à sa prochaine mise à jour.
- Si tu refuses : rien ne s'écrit ; ce que tu en dis reprend la spécification.
- Sans réponse : T-0327 attend ; l'autre tâche du lot avance, et une passation se prépare avant d'attendre, pour que tu puisses répondre dans une session neuve.

## Recommandation

Valider le format proposé. Vérifié : un adaptateur porte déjà des commandes propres au projet (`[[steps]]`), lancées de la même façon et protégées de même ; le dossier d'aujourd'hui ne lit rien de l'adaptateur. Supposé : chess peut fournir sa trajectoire d'Elo par une commande qui lit ses résultats déjà mesurés, sans relancer de parties, et 4 000 octets suffisent à une trajectoire.

## Réponses possibles

- `valider` — le format proposé ; le code de T-0327 se fait dans ce lot.
- `chemins-seuls` — seulement `path`, sans `command` ; la spécification et le code s'y réduisent.
- `fichier-a-part` — un fichier protégé à part, hors de l'adaptateur ; la spécification se reprend d'abord.
- `refuser` — rien ne s'écrit ; la spécification se reprend sur ce que tu en dis.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
