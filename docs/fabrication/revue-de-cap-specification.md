# La revue de cap du produit : spécification

Spécification de B-0466, sur la forme que Théo a tranchée (D-0323) : la
revue de cap de l'atelier rendue générique, un skill posé par
l'installeur, tous les N lots, un relecteur sans contexte, une part
calculée pour tout projet, au plus trois suggestions que l'humain retient
ou écarte. T-0325 en pose la procédure, le réglage et le rendez-vous ;
T-0326, la part calculée de son dossier. Les entrées propres au projet,
fournies par son adaptateur, viennent dans un second temps (T-0327) :
leur section, « Les entrées propres au projet », est à la fin.

## Ce qui manque aujourd'hui

Le suivi du backlog dit si les tâches avancent, pas si elles servent le
but du projet. Un chantier qui tourne en boucle, une réserve qui grossit,
une amélioration évidente que personne ne propose ne se voient qu'à la
question de l'humain. L'atelier tient depuis novembre une revue de cap à
intervalles fixes (D-0145, le skill `direction-review` de ce dépôt) ;
Théo y a retenu des suggestions, et veut qu'elle juge aussi le fond, ce
qu'elle fait le plus souvent (C-0038). Chess l'a demandée au socle
(constat 11 du 16 décembre, `docs/fabrication/chess/retours-2026-12-16.md`).
Un projet installé n'en a aucune.

## Ce que juge la revue

**La question.** L'effort va-t-il là où est le but du projet ? Et, sur le
fond : ce qui se répète d'un lot à l'autre (un sujet qui revient, la
correction d'une correction), l'origine des entrées (usage réel ou revue),
les angles morts (entrées anciennes jamais menées, doublons, frictions que
le journal redit sans entrée), les améliorations évidentes que personne ne
propose.

**Le but écrit.** Le relecteur juge contre ce que le projet a écrit de
son but, là où le socle le range : la partie du fichier d'instructions qui
précède la section du socle, la mémoire canonique, les titres des jalons
ouverts, et le document de cadrage archivé dans `memory/archives/`, s'il
y en a un. Un projet sans but écrit nulle part reçoit d'abord cette
suggestion : l'écrire.

**La fenêtre.** Depuis la dernière revue de cap ; l'historique d'avant
sert à voir les boucles. Pour la première, tout l'historique.

## Son rendez-vous

**Le rythme.** Le réglage `[direction_review] every_batches` des
garde-fous, 5 par défaut : la revue de cap se tient à la clôture du
N-ième lot clos depuis la dernière. Une valeur qui n'est pas un nombre
vaut le défaut, comme `[batches] max_tasks`. Le cliquet la juge : plus bas
est plus strict, la relever assouplit et exige une demande validée. Elle se
tient aussi à la clôture d'un jalon, et quand l'humain la demande ; ces
deux-là, le skill les dit, l'état ne les calcule pas.

**Ce qui marque une revue.** L'entrée du journal qui la consigne porte le
champ `revue-de-cap` (`direction-review` en anglais) : le plus haut lot du
backlog au moment de la revue, de chaque zone que la mémoire tient, comme
le champ `trié` d'un besoin de la réserve (ADR-0118). Une entrée publique
ne nomme qu'un lot public ; en mode privé, l'entrée de la revue est privée
et nomme le plus haut lot de chaque zone. `socle direction` imprime la
valeur à écrire.

*Changé le 28 décembre (B-0551)* : la valeur est le dernier lot clos, puis
les lots d'un numéro plus petit encore ouverts, qui comptent une fois clos ;
la mémoire n'a plus qu'une zone (ADR-0178). `engine/socle/FORMAT.md` fait
foi.

**Le compte.** Pour chaque zone, le plus haut lot que nomme un champ
`revue-de-cap` du journal ; les lots clos (`fait`) de cette zone, non
basculés, dont le numéro le dépasse, comptent. Sans aucun champ, tous les
lots clos de la zone comptent : un projet installé reçoit sa première
revue au N-ième lot clos, ou tout de suite s'il en a déjà N. La somme des
deux zones atteint N : la revue est due.

**L'état** la signale alors, sous le backlog, une ligne au rang de ce qui
informe : le nombre de lots clos depuis la dernière revue, le rythme, et
que la revue se tient avant le lot suivant, par le skill
`socle-direction-review`. Avant, rien ne paraît. Le calcul ne lit que la
mémoire de l'arbre de travail, sans git : l'état reste rapide.

## Qui la tient

Un relecteur neuf, sous-agent sans copie isolée, qui ne mène aucun lot :
il n'a pas intérêt à finir celui en cours. Son modèle est celui du
relecteur du skill `socle-review`. Il lit et calcule ; il n'écrit rien
dans le dépôt. Le moteur ne lance aucun agent : il prépare le dossier, et
le skill dit le reste.

## Son dossier

`socle direction` imprime ce que reçoit le relecteur, qui le lit sans
explorer :

1. **La fenêtre** : la dernière revue, son entrée du journal et le commit
   qui l'a écrite, ou « première revue : tout l'historique » ;
2. **Le but écrit** : les chemins, parmi ceux de « Le but écrit », qui
   existent dans le projet ;
3. **La part calculée** (T-0326), qui compare la mémoire du commit de la
   dernière revue à celle de l'arbre de travail :
   - les entrées du backlog ouvertes et closes dans la fenêtre, par forme
     (besoins, tâches, lots, jalons) : ouvertes, absentes au commit de la
     revue et présentes aujourd'hui ; closes, ouvertes alors ou depuis et
     closes aujourd'hui, `fait` et `abandonné` à part ;
   - les besoins rouverts : clos au commit de la revue, ouverts
     aujourd'hui ;
   - les lots repoussés : ouverts au commit de la revue et toujours
     ouverts ; les tâches déplacées : dans le `après` d'un lot alors, dans
     celui d'un autre aujourd'hui ;
   - la réserve : sa taille alors et aujourd'hui, les besoins entrés et
     sortis ;
   sans dernière revue, la comparaison se fait avec une mémoire vide, et
   le dossier le dit ; un commit introuvable (un clone superficiel) aussi,
   avec la commande qui complète l'historique ;
4. **Les commandes du reste**, sans leur sortie : la feuille de route,
   l'index du backlog, l'historique par dossier (`git log --shortstat`),
   le journal par `grep`, l'index des décisions ;
5. **Ce qu'il rend** et **ses interdits**, ci-dessous ;
6. **La valeur du champ** `revue-de-cap` que l'entrée du journal de cette
   revue écrira.

## Ce qu'elle rend, et où cela s'écrit

**Le relecteur rend** au plus trois suggestions, la plus utile d'abord,
chacune avec ce qu'elle propose, sa preuve (chiffrée, avec les
identifiants, commits et commandes qui la redonnent) et ce qu'elle
changerait. « Rien à suggérer » est une réponse. Puis, en quelques lignes,
ce qu'il a regardé sans rien trouver. Si les ouvertures du backlog
rattrapent les fermetures, c'est sa première suggestion. Interdits :
écrire dans le dépôt, ouvrir une entrée, une suggestion sans preuve.

**L'agent qui orchestre** vérifie chaque preuve en relançant ses
commandes ; une preuve qui ne tient pas fait tomber sa suggestion, et il
le dit. Il donne les suggestions à l'humain dans la conversation, chacune
compréhensible seule (ce que c'est, sa preuve, ce que changerait la
retenir), et lui demande pour chacune de la retenir ou de l'écarter. Rien
n'entre au backlog sans son accord.

**Au journal**, une entrée « Revue de cap » : la fenêtre, les suggestions
et leurs preuves, celles tombées à la vérification, le modèle et le coût,
avec le champ `revue-de-cap`. Elle se commite et se pousse avant
d'attendre la réponse. La réponse de l'humain se consigne en séance
(skill `socle-request`) ; ce qu'il retient entre au backlog, au lot dont
la règle s'applique ; ce qu'il garde de côté reste au journal, et la revue
suivante le rejuge, preuves relancées.

## Où cela s'écrit dans le produit

- le skill `engine/socle/templates/skills/socle-direction-review/`, en
  français et en anglais, que l'installeur pose avec les autres ;
- le réglage, dans le gabarit des garde-fous, et sa règle au cliquet ;
- le champ `revue-de-cap`, dans `engine/socle/FORMAT.md` (le journal) ;
- la ligne de l'état, la commande `socle direction` et le réglage, dans le
  guide ;
- le skill nommé dans la section du socle d'`AGENTS.md`, « Les skills » ;
- la note de version, française et anglaise.

## Dans l'atelier

Le skill `direction-review` de ce dépôt devient ce qui s'ajoute ici au
skill du produit, comme `delegate-lot` pour `socle-batch` : le but est
`docs/fabrication/but-et-tri.md`, puis le cadrage ; les coûts se lisent
aussi dans `docs/fabrication/consommation.md`. Le compte part de la revue
21, tenue à la clôture de L-0089 (J-2026-12-20-L) : une entrée du journal
le consigne, avec `revue-de-cap : L-0089`.

## Les tests

- l'installeur pose `socle-direction-review` dans un projet, en français
  et en anglais, et le skill passe les contrôles des skills ;
- l'état signale la revue due au N-ième lot clos depuis la dernière, pas
  avant ; N se règle ; sans revue au journal, tous les lots clos
  comptent ; un lot basculé ne compte pas ;
- le cliquet refuse le rythme relevé sans demande, et laisse le baisser ;
- une mesure par test de la part calculée, sur un backlog d'essai :
  entrées ouvertes et closes, besoins rouverts, lots repoussés et tâches
  déplacées, réserve ;
- le dossier porte la part calculée, la fenêtre et la valeur du champ ; il
  dit la première revue, et le commit introuvable.

## Les entrées propres au projet

Spécification de T-0327, le second temps de D-0323.

**Ce qui manque.** La part calculée dit ce qui bouge dans le backlog, pas
si le projet approche son but. Chez chess, ce sont la force du moteur
(la trajectoire de son Elo), le calibrage de ses attendus, le gain et le
coût de chaque chantier : des mesures du domaine, que le moteur du socle
ne connaît pas et ne doit pas connaître. Le projet les déclare ; le
relecteur, sans contexte, les reçoit avec ce qu'elles mesurent.

**Où elles se déclarent.** Dans l'adaptateur du projet,
`.socle/adapter.toml`, et dans chacun des autres langages d'un projet
qui en a plusieurs : un fichier protégé, que seul l'humain change. Ce que la revue lance et fait lire est
ainsi choisi par lui, comme la commande des tests. Une table par entrée :

```toml
[[direction_review.inputs]]
title = "La trajectoire de l'Elo"
about = "L'Elo du moteur à chaque mesure, contre la même référence ; le but écrit : 2200"
command = "python3 tools/elo.py --history"

[[direction_review.inputs]]
title = "Le registre gain-coût"
about = "Chaque chantier, son gain mesuré et son coût"
path = "docs/gain-cout.md"
```

- `title` : le nom de l'entrée dans le dossier ;
- `about` : ce qu'elle mesure et comment la lire contre le but ; le
  relecteur n'en sait rien d'autre ;
- `command` ou `path`, l'un des deux :
  - `command` se lance à la racine du projet quand `socle direction`
    imprime le dossier, comme une étape de l'adaptateur, sans entrée
    standard ; sa sortie, ses deux flux mêlés dans leur ordre, entre
    au dossier, bornée à 4 000 octets, coupée au-delà avec une ligne qui
    le dit. Elle lit des mesures déjà faites, elle n'en fait pas : la
    revue ne relance pas un banc. Son délai, `timeout`, est de 60 secondes
    par défaut. Un échec (un code non nul, le délai dépassé) n'empêche pas
    le dossier : il y paraît, avec le code et les dernières lignes de la
    sortie ;
  - `path`, un fichier ou un dossier du projet, que le relecteur lit
    lui-même : le dossier le nomme, ou dit qu'il manque.

Les clés sont en anglais, comme toutes celles de l'adaptateur ; `title`
et `about` s'écrivent dans la langue du projet, que le moteur ne traduit
pas.

**Dans le dossier.** Une section « Les entrées propres au projet », après
« Le but écrit », qu'elles mesurent : chaque entrée dans l'ordre de son
adaptateur, le principal d'abord, avec son titre, son `about`, puis sa
sortie dans un bloc de code, ou son chemin. Avec plusieurs adaptateurs,
chacune nomme le sien. « Ce que tu rends » ajoute qu'une preuve peut
citer une entrée par son titre. Un projet dont aucun adaptateur n'en
déclare reçoit le dossier d'aujourd'hui, à l'octet près.

**Une entrée mal formée**, sans `title`, ou sans `command` ni `path`, ou
avec les deux, ou avec une valeur d'un mauvais type, ou un `path` qui sort
du projet, paraît au dossier comme telle, avec le fichier qui la
porte, et ne se lance pas. L'agent le dit à l'humain, seul à pouvoir
corriger l'adaptateur. Aucun contrôle nouveau : l'adaptateur ne se lit
pour cela qu'à la revue.

**L'installation et la mise à jour.** Aucun adaptateur maintenu ne
déclare d'entrée : elles sont propres au projet. Une copie qui en ajoute
devient une copie adaptée, gardée aux mises à jour, comme celle qui
ajoute une étape (`[[steps]]`).

**Ce que cela ouvre.** Une commande nouvelle que lance le socle, à la
revue, à la main de l'agent ; mais elle vient d'un fichier protégé,
qu'aucun agent n'écrit, comme les étapes de `verify` : rien que l'humain
n'ait écrit ne s'y lance. Aucun garde-fou ne change.

**Où cela s'écrit dans le produit.** `engine/socle/direction.py` ; une
section de `engine/socle/adapters/README.md`, le contrat des
adaptateurs ; le paragraphe de la revue de cap du guide, en français et
en anglais ; une phrase du skill `socle-direction-review` (« Son
dossier »), et sa copie protégée ; la note de version, française et
anglaise.

**Les tests.**

- une entrée `command` : sa sortie au dossier, sous son titre et son
  `about` ; une sortie trop longue, coupée et dite ; une commande qui
  échoue ou dépasse son délai : son code au dossier, le dossier imprimé ;
- une entrée `path` : son chemin, ou qu'il manque ;
- une entrée mal formée : dite, et non lancée ;
- deux adaptateurs : chaque entrée nomme le sien ;
- sans entrée déclarée : le dossier inchangé, à l'octet près ;
- le dossier en anglais, pour un projet en anglais.
