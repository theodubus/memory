---
name: socle-private-memory
description: Travailler avec la mémoire privée du projet, quand la politique en choisit une : où écrire le contenu nouveau, basculer une entrée publique en privé, commiter en mode compagnon, ajouter un terme privé, faire relire avant publication ; et la mettre en place. À utiliser avant d'écrire une entrée, de commiter, de fusionner ou de pousser dans un projet qui a une mémoire privée, et quand l'humain en veut une.
---

# La mémoire privée

Si la politique en choisit une (`[private] mode`, dans
`.socle/policy.toml`), une partie de la mémoire vit dans une zone privée,
sous memory/private/. L'état dit si elle est disponible ; indisponible, on
ne conclut pas sur ce qui en dépend.

## Écrire

- Le contenu nouveau va dans la zone privée pour les couches que la
  politique rend privées : `socle new` le fait par défaut.
- Une consigne de l'humain sur une entrée précise se suit par
  `socle new … --private` ou `--public`. Toutes les couches privées, rien de
  nouveau ne s'écrit en public : un contrôle le refuse.
- Un nom privé nouveau (une idée, un client) s'ajoute à la liste des termes
  privés ; seul l'humain en retire :

```sh
python3 .socle/socle private term <terme>
```

## Basculer une entrée publique en privé

```sh
python3 .socle/socle private move <ID>
```

L'historique public garde l'ancien texte : le dire à l'humain.

## Convertir toute la mémoire publique

Une seule fois, avant d'écrire en privé : la politique rend privées toutes
les couches (`[private] layers`), et une demande que l'humain a validée,
posée en public (`--public`), nomme la commande.

```sh
python3 .socle/socle private convert
```

Elle garde les réponses de l'humain et ses consignes mot pour mot, et les
identifiants des lignes citées (`>`) et des guillemets ; elle n'écrit rien
si elle refuse. Elle nomme les fichiers publics qui citent une entrée devenue
privée : y dire la chose en clair, sans son identifiant, dans le code aussi.
Dans un dépôt neuf, la lancer avant le premier commit, pour que la mémoire ne
soit jamais publique.

## Ne rien recopier en public

Rien de privé ne se recopie en public : ni un identifiant `P…`, ni son
contenu, ni dans un message de commit, une pull request ou un commentaire.
Les hooks et la CI refusent une fuite.

## Commiter en mode compagnon

Un changement privé se commite dans le dépôt privé, puis le verrou avance
dans le dépôt public :

```sh
python3 .socle/socle private lock
```

Le dépôt privé se pousse avant le public, sur une branche du nom de la
sienne : la commande que donne `private lock`, ou le refus du hook avant
push. Sinon la CI ne trouve pas le commit du verrou, et il disparaît avec le
conteneur.

La branche principale du dépôt privé avance une fois la branche publique
fusionnée, au commit de son verrou : c'est là que l'humain lit la mémoire.
L'agent la pousse seul, sans jamais la forcer ; tant qu'elle est en retard,
l'état en donne la commande.

Quand la branche publique reçoit la branche par défaut (`git merge
origin/main`), son verrou est en conflit : la mémoire privée reçoit de même
le commit du verrou d'en face, que la deuxième commande donne, puis le
verrou avance et entre dans la fusion. Garder un seul des deux perdrait ce
que l'autre session a écrit.

```sh
git -C memory/private fetch origin
git show origin/main:.socle/private.lock
git -C memory/private merge <commit>
python3 .socle/socle private lock
```

Un numéro privé que les deux sessions ont pris est refusé : `python3
.socle/socle renumber <ID>` donne à celui de la branche le prochain libre.

## Relire un lot privé

Son dossier (`socle review`) porte ses entrées privées : il s'écrit hors du
dépôt, et rien n'en sort, ni vers GitHub ni vers un service extérieur.

## Retrouver le dépôt privé

Le démarrage le clone au verrou quand il manque, si l'humain en a donné
l'adresse (la variable `SOCLE_PRIVE_DEPOT`, ou `[private] repo` de la
politique). En session cloud, ne pas l'attacher à la session : à plusieurs
dépôts, elle ne charge plus les hooks du projet. Le dire à l'humain, dont
l'ordinateur a accès au dépôt privé. Ailleurs, un clone refusé se relance une
fois l'accès rétabli :

```sh
python3 .socle/socle private recover
```

Quand le verrou avance par le dépôt public, à la reprise d'une passation par
exemple, la mémoire privée le suit, et jamais l'inverse ; le commit du verrou
perdu, elle prend le dernier que son dépôt a, et l'humain l'apprend :

```sh
python3 .socle/socle private extract
```

## Faire relire avant publication

Si la politique exige une relecture (`[private] review`), montrer à
l'humain ce qui part, puis consigner son accord avec son texte exact, à
chaque push ou par lots :

```sh
python3 .socle/socle reviewed --relayed --by <nom> --quote-file <fichier>
```

## Une demande privée

Chiffrée, elle ne se lit pas sur GitHub : la donner en entier dans la
conversation.

## La mettre en place

Pas en session cloud : attaché à la session, un second dépôt en éteint les
hooks ; non attaché, il lui reste fermé. Le dire à l'humain qui la demande :
elle se met en place, et sert, sur un ordinateur.

L'agent fait tout, sauf la clé d'accès de la CI, sous un seul accord.

1. **L'accord, dans la conversation, avant de rien changer** : aucune
   demande ne se commite tant que la mise en place n'est pas finie. Dire le
   dépôt privé à créer et son nom, les couches qui deviennent privées, les
   deux fichiers protégés qui changent, par leur chemin,
   `.socle/policy.toml` et `.socle/engine.lock`, et, si le projet a une
   mémoire à rendre privée, `socle private convert`, nommée. Garder la
   question et la réponse, mot pour mot, chacune dans un fichier hors du
   dépôt : `--protected` refuse un fichier que la question ne nomme pas.
2. L'accord donné, le dépôt privé, vide, sur le compte de l'humain : `gh api
   user/repos -f name=<nom> -F private=true` ; refusé, le lui demander, et
   attendre.
3. Le reste d'un trait, sur la branche de travail. L'installeur écrit d'abord
   le mode et les couches dans la politique : `python3 .socle/socle install
   --target . --private compagnon --private-layers all`. Puis ces commandes,
   sans `--public` ni `private convert` si rien n'est à convertir :

```sh
python3 .socle/socle private setup --repo <adresse>
python3 .socle/socle decision "<la décision>" valider --question-file <question> \
  --protected --public --relayed --by <nom> --quote-file <citation>
python3 .socle/socle private convert
git -C memory/private add -A
git -C memory/private commit -m "<message>"
python3 .socle/socle private lock
git -C memory/private push origin HEAD:refs/heads/<branche>
git add -A
git commit -m "<message>"
git push -u origin <branche>
```

4. Donner à l'humain, tels quels, les gestes que `private setup` a
   imprimés : la clé, qu'il crée et range seul, et l'adresse à donner à ses
   clones neufs. Sans la clé, la CI ne lit pas sa réponse, et refuse la branche.

À la place de `all`, les couches voulues, séparées par des virgules ; la
conversion les veut toutes. Une couche ajoutée plus tard s'écrit de même :
l'installeur, puis une demande.

`socle private install`, qui crée aussi la clé, est réservé à l'humain.
