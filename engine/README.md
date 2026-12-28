# Socle

**Confier un projet de code à un agent d'IA sur la durée, comme à un
développeur qui ne perd jamais le fil.**

L'agent se souvient de ce qui a été décidé et fait, sait où en est le projet
et ce qui vient ensuite, vérifie son propre travail, et ne vient vous
chercher que pour les vraies décisions. Vous gardez la direction sans avoir à
surveiller chaque pas.

Le socle s'installe dans un dépôt git. Il se compose d'une mémoire, des
fichiers versionnés avec le code, et d'un moteur qui la remet à l'agent et
contrôle ce qu'il produit.

## Ce qu'il change

| Un agent de code seul | Avec le socle |
| --- | --- |
| repart de zéro à chaque session | reçoit au démarrage l'état du projet, les décisions et vos consignes |
| affirme ce qu'il n'a pas vérifié | donne la preuve de ce qu'il dit mesuré, et marque le reste « supposé » ; un fichier ou un commit inventé est refusé |
| ajuste un test pour qu'il passe | se voit refuser un résultat attendu changé sans votre accord |
| dit « corrigé » | prouve le correctif par un test qui échouait avant |
| laisse ses notes et la documentation dériver | est renvoyé au travail tant que la mémoire, et les documents que le projet a liés à ce code, ne suivent pas |
| peut pousser, publier ou effacer par erreur | est arrêté avant l'action irréversible |
| demande trop, ou ne demande pas | décide ce qui est réversible, et pose le reste en une demande qui se lit seule |
| s'arrête avec la conversation | passe la main à une session neuve, qui reprend au même point ; dans le cloud de Claude Code, elle part même seule |

## Un exemple

```mermaid
flowchart TD
    M(["Vous : « ajoute l'export en PDF »"]) --> L["<b>L'agent annonce le travail</b><br/>et s'y met"]
    L --> T["code, tests, documentation, mémoire"]
    T --> C{"les contrôles<br/>du socle"}
    C -->|"refusé : une fonction<br/>sans test"| T
    C -->|vert| P["pull request, puis CI"]
    P --> R["<b>Le récap</b><br/>Pour toi : relire et fusionner<br/>Ensuite : l'import"]
    R --> S["<b>La session suivante</b><br/>reprend à l'import,<br/>sans rien réexpliquer"]
```

## Est-ce pour vous ?

**Oui**, pour un projet qui dure des semaines, mené surtout par un agent, et
dont vous voulez pouvoir répondre.

**Non**, pour un script d'un soir, ou si vous relisez vous-même chaque ligne :
la mémoire et les contrôles prennent une part du temps et des jetons de
l'agent.

**Ce qu'il faut** : Python 3.11 ou plus récent, git, et un projet en Python,
JavaScript ou TypeScript, Rust, Go, Java, Kotlin, Ruby, PHP ou C# (un autre
langage se [décrit](socle/adapters/README.md)). L'installeur reconnaît seul
les langages du projet, plusieurs compris. Claude Code et GitHub donnent la
protection entière ; un autre agent n'a que les hooks git et la CI.

## Tout ce qu'il fait

**Se souvenir**

- [La mémoire du projet](socle/HOW-IT-WORKS.md#pourquoi-se-fier-à-la-mémoire) :
  faits prouvés, décisions, journal, chantier en cours.
- [Vos consignes](socle/HELP.md#2-confier-du-travail), gardées mot pour mot et
  rappelées à chaque session.
- [Les noms à ne pas publier](socle/HELP.md#6-entretenir), tenus hors du code.

**Avancer**

- [Le backlog et la feuille de
  route](socle/HELP.md#3-savoir-où-en-est-le-projet), calculée, jamais écrite à
  la main.
- [Des lots](socle/HOW-IT-WORKS.md#comment-le-travail-avance) annoncés, menés,
  relus, par un autre agent si l'enjeu le demande, et livrés en pull request.
- [L'enchaînement des sessions](socle/HELP.md#lenchaînement-des-sessions),
  automatique ou à la main, et la reprise après une limite d'usage.
- [Des noms de session](socle/REFERENCE.md#le-nom-des-sessions-et-leur-archivage)
  qui disent ce qui vous attend.
- [Des skills](socle/HELP.md#faire-écrire-un-skill) pour les procédures qui
  reviennent.

**Vérifier**

- [Une quarantaine de contrôles](socle/REFERENCE.md#les-contrôles), pendant le
  travail, au commit et en CI.
- [Des tests eux-mêmes
  surveillés](socle/HOW-IT-WORKS.md#pourquoi-se-fier-aux-tests), jusqu'au
  balayage de mutation.
- [Des garde-fous](socle/HOW-IT-WORKS.md#pourquoi-se-fier-aux-garde-fous) dont
  les seuils se durcissent librement et ne se relâchent qu'avec vous.
- [Une revue de cap](socle/HOW-IT-WORKS.md#comment-le-travail-avance), tous les
  cinq lots : l'effort sert-il encore le but ?

**Décider**

- [Des demandes](socle/HELP.md#4-répondre-à-lagent) qui se lisent sans le
  contexte, avec options et recommandation.
- [Une politique d'autonomie](socle/REFERENCE.md#la-politique-dautonomie) que
  vous seul écrivez, [fusion par
  l'agent](socle/HELP.md#la-fusion-par-lagent) comprise si vous la permettez.

**S'adapter**

- [Un projet existant](socle/HELP.md#1-démarrer), adopté sans tout corriger
  d'abord.
- [Plusieurs langages](socle/REFERENCE.md#les-langages-du-projet) dans un même
  dépôt.
- [Une copie publique](socle/HELP.md#6-entretenir) pour la CI d'un projet
  privé.
- [Le ménage des branches](socle/REFERENCE.md#les-branches) et des prototypes.
- [La mise à jour](socle/HELP.md#6-entretenir), l'envoi d'un défaut, la mesure
  de ce qu'une session a coûté.
- La mémoire et les messages en français ou en
  [anglais](socle/REFERENCE.md#la-commande-dinstallation).

## Ses limites

- Il vérifie que ce qui est affirmé existe, pas que c'est juste ; que les
  tests éprouvent le code, pas que le besoin est le bon.
- Il arrête les erreurs d'un agent qui coopère, pas un agent qui chercherait
  à le contourner.
- Seule la CI ne se contourne pas, et à condition que GitHub l'exige avant
  toute fusion, un réglage qu'il n'offre pas à un dépôt privé d'un compte
  gratuit.

Chaque protection et ce qu'elle laisse passer :
[le fonctionnement](socle/HOW-IT-WORKS.md).

## Installation

Donner ce prompt à l'agent, dans une session ouverte sur le dépôt du projet,
avec votre compte GitHub et votre prénom à la place des chevrons :

```text
Installe le socle dans ce projet. Son dépôt public se clone sans être ajouté à la session :
1. git clone --depth 1 https://github.com/theodubus/socle /tmp/socle
2. Sur ta branche de travail, depuis la racine du dépôt : PYTHONPATH=/tmp/socle python3 -m socle install --target . --owner @<compte GitHub> --human <prénom> (ajoute --adoption si le projet a déjà du code).
3. Suis les étapes « Et maintenant » de l'installeur, puis commite, pousse et ouvre la pull request.
4. Dis-moi ce qui me revient : fusionner la pull request, protéger la branche par défaut. Le travail continuera dans une session neuve.
```

Dans un terminal, `--adoption` de même si le projet a déjà du code :

```sh
git clone --depth 1 https://github.com/theodubus/socle /tmp/socle
cd <projet>
PYTHONPATH=/tmp/socle python3 -m socle install --target . --owner @<compte GitHub> --human <prénom>
```

L'installation ajoute `.socle/` (le moteur et ses réglages), `memory/` (la
mémoire, vide), `AGENTS.md`, les hooks et les skills de Claude Code, et sa CI
sous `.github/`, à côté de la vôtre. Un `AGENTS.md` déjà là garde son texte ;
un `CLAUDE.md` devient `AGENTS.md`, sauf si un autre fichier du projet le
nomme. La suite, étape par étape : [le guide](socle/HELP.md#1-démarrer). Les
options : [la référence](socle/REFERENCE.md#1-installer-et-initialiser).

## Documentation

| Document | Répond à |
| --- | --- |
| [Le guide](socle/HELP.md) | Que faire, et que dire à l'agent ? |
| [Le fonctionnement](socle/HOW-IT-WORKS.md) | Comment ça marche, et jusqu'où s'y fier ? |
| [La référence](socle/REFERENCE.md) | Que fait exactement ce contrôle, ce réglage, ce cas rare ? |
| [Le format de la mémoire](socle/FORMAT.md) | Comment s'écrit chaque fichier de `memory/` ? |
| [Les adaptateurs](socle/adapters/README.md) | Comment décrire un langage ? |
| [Les notes de version](socle/CHANGES.md) | Qu'est-ce qui a changé ? |

Version <!-- valeur:version -->0.6.0<!-- /valeur -->, en développement : des projets réels
s'en servent, et chaque version dit ce qu'elle change pour eux. Ce
dépôt ne contient que le produit, publié à chaque version sous une étiquette
à son numéro.

[Licence MIT](https://github.com/theodubus/socle/blob/main/LICENSE).
