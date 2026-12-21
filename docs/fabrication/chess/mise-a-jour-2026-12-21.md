# La mise à jour de chess du 21 décembre 2026, et son tri

Théo a lancé la mise à jour lui-même, par « mets à jour le socle » dans
une session de chess (D-0337), puis a collé son compte rendu dans la
conversation de l'atelier le 21 décembre (J-2026-12-21-W). Le texte est
celui de chess, tel quel, dans un bloc : ses chemins et ses identifiants
sont ceux de chess. turtle_survival n'est pas encore mis à jour.

````text
La ligne de l'installeur, mot pour mot
« mise à jour : moteur 0.2.0 (dernière note 2026-12-15-e) → 0.2.0 (dernière note 2026-12-21-d) ». Il y a vingt-sept notes nouvelles, de 2026-12-16-a à 2026-12-21-d.

La seule note qui demande un geste : 2026-12-20-h, la revue de cap

• Elle dit : « À faire : quand l'état dit la revue de cap due, la tenir, à la clôture du lot, par le skill socle-direction-review, avant d'annoncer le suivant. Un projet qui tenait déjà une revue de cap à lui consigne d'abord au journal la dernière, avec le champ revue-de-cap du plus haut lot de l'époque : le compte part de là. »
• Ce qu'elle a fait faire :
  ◦ chess n'avait jamais tenu de revue, il n'y avait donc rien à consigner. L'état l'a dite due tout de suite, sur 52 lots clos.
  ◦ Elle a attendu tes entrées et ta validation (B-0143), puis s'est lancée tout à l'heure. Le relecteur tourne encore.

Les vingt-six autres notes ne demandent rien. Leurs titres sont dans .socle/engine/socle/CHANGES.md.

Les fichiers protégés changés : 47 au total.

• Le verrou .socle/engine.lock.
• 41 fichiers du moteur, dont un module nouveau, direction.py.
• Cinq skills : socle-batch, socle-direction-review (nouveau), socle-handoff, socle-request et socle-update.

Tu les as approuvés par D-0091, et ils sont sur main par #420. La politique, l'adaptateur, les garde-fous, les réglages de Claude Code, la CI du socle et CODEOWNERS n'ont pas changé.

Les refus du hook pendant la mise à jour : un, pas aucun. Le commit des fichiers protégés (git commit -m "Mettre à jour le socle 0.2.0" …) a été refusé une fois, pour deux contrôles :

• memoire.lectures : la consigne C-0023 citée sans son empreinte dans l'entrée de journal de la mise à jour. C'est le constat 16, déjà transmis.
• memoire.budgets : le chantier actif faisait 1 896 octets pour un budget de 1 650 ; je l'ai réécrit plus court.

J'avais écrit « aucun » dans le premier compte rendu et au journal (J-2026-12-21-N) avant ce refus. Le journal ne se modifie pas : la correction ira dans une nouvelle entrée, avec la revue de cap.

Ce qui a gêné

• Pendant l'installation, rien.
• L'installeur signale deux réglages nouveaux du gabarit de la politique, que la tienne n'a pas : prune_branches et [handoff] week_ceiling. C'est ton fichier : je n'y ai pas touché.
• Il signale aussi un réglage des garde-fous non déclaré, [direction_review] every_batches. Je l'ai laissé à sa valeur par défaut, 5 lots.
• Après la mise à jour, quatre frictions : ce sont les constats 26 à 29 des retours.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, les deux signalements de l'installeur
vérifiés dans son code (`engine/socle/installer.py`). Aucun point n'est
une gêne que Théo nomme lui-même.

- **La note de la revue de cap (2026-12-20-h)** a fait ce qu'elle devait :
  la revue dite due sur les 52 lots clos d'un projet qui n'en avait
  jamais tenu, et tenue après la déclaration des entrées propres de
  chess. C'est la revue sur laquelle B-0466 se juge (D-0337).
- **Le refus de `memoire.lectures`** (la consigne C-0023 de chess citée
  sans son empreinte) : le constat 16 du 16 décembre
  (`docs/fabrication/chess/retours-2026-12-16.md`), écarté alors parce
  que ses trois refus coûtaient un appel chacun (J-2026-12-16-E), « il
  revient s'il est revu ». Il est revu : un refus à chacune des deux
  mises à jour. Il se rejuge avec les constats 26 à 29, dont le texte
  n'est pas encore là, et le constat 16 tel que chess l'a peut-être
  complété.
- **Le refus de `memoire.budgets`** (le chantier actif à 1 896 octets
  pour 1 650) : le contrat d'une couche bornée, qui donne sa voie ; un
  appel pour le réécrire. Écarté. Ce n'est pas le cas de B-0405, une
  couche presque pleine que l'entrée suivante ferait déborder : ici,
  c'est l'entrée elle-même qui dépasse.
- **« Aucun » écrit avant le refus** : une faute de l'agent de chess, vue
  et corrigée par lui dans la même session. Le skill `socle-update` fait
  dire chaque refus avec sa commande ; l'erreur vient d'un compte fait
  avant le dernier commit. Écarté ; il revient s'il est revu.
- **`prune_branches` et `[handoff] week_ceiling`**, absents de la
  politique de chess : deux réglages en commentaire dans le gabarit, dont
  la valeur par défaut vaut sans eux (l'agent supprime ses branches déjà
  fusionnées ; la passation programmée recule au-delà de 75 % de la
  semaine). L'installeur montre l'écart, et l'agent n'a pas touché au
  fichier de Théo, comme il le doit. Rien à faire, sauf si Théo veut
  chez chess une autre valeur, comme les 85 % de l'atelier. Écarté.
- **`[direction_review] every_batches`**, non déclaré dans les
  garde-fous : l'installeur liste les réglages du gabarit absents du
  fichier du projet ; absent, il vaut 5. Écarté.
- **Les constats 26 à 29** : reçus ensuite, triés plus bas.

Rien n'entre au backlog sur ce compte rendu seul.

## La revue de cap de chess et les constats 26 à 29

Théo a collé ensuite, le même jour, le dossier que l'atelier lui avait
demandé pour juger B-0466 (J-2026-12-21-X) : les entrées propres déclarées,
la section du dossier qui les montre, l'entrée de journal de la revue, ses
réponses, ce qui a gêné pendant la revue et les constats 26 à 29. Le texte
est celui de chess, tel quel, sans ses dernières lignes sur l'état de sa
session.

````text
Voici le dossier pour l'atelier du socle, chaque partie dans un bloc à copier tel quel.

1. Les entrées [[direction_review.inputs]] de l'adaptateur (ton commit 07a71f7)

[[direction_review.inputs]]
title = "La force absolue, le réseau qui joue et l'étalon"
about = "Le but (C-0018, C-0019) : le meilleur Elo possible, sans cible, à toutes les cadences classiques ; le cap se juge donc au rythme. F-0011 : la force absolue sur la liste CCRL 40/15 et sa date ; F-0007 : le réseau qui joue et son gain sur le précédent ; F-0015 : ce que vaut un doublement du temps, pour convertir un gain de vitesse en Elo. Une force absolue ancienne, ou un réseau qui joue depuis longtemps, dit un rythme qui ralentit."
command = "python3 .socle/socle show F-0011 F-0007 F-0015"

[[direction_review.inputs]]
title = "Les verdicts mesurés, du plus ancien au plus récent"
about = "Les titres des entrées du journal qui portent une mesure avec son intervalle (± à 95 %), hors archives, les vingt dernières par date. Chaque verdict est relatif à sa référence (le moteur d'avant), presque tous à 8+0,08 : ils ne s'additionnent pas en une force absolue, ils disent le rythme des gains et ce qui a été tenté. Quelques lignes ne sont pas des Elo (un taux, un étalonnage) : leur titre le dit."
command = '''grep -hE "^## J-[0-9]{4}-[0-9]{2}-[0-9]{2}-[A-Z]+ — .*[0-9],[0-9]+ ± [0-9]+,[0-9]+" memory/journal/*.md | grep -v "Archive de" | awk '{split($2,a,"-"); printf "%s-%s-%s %02d %s\t%s\n", a[2],a[3],a[4], length(a[5]), a[5], $0}' | sort | cut -f2 | tail -n 20'''

2. La section « Les entrées propres au projet » du dossier socle direction, telle que le relecteur l'a reçue

## Les entrées propres au projet

Des mesures du domaine du projet, que déclarent ses adaptateurs (`[[direction_review.inputs]]`) : chacune dit ce qu'elle mesure, et se lit contre le but écrit.

### La force absolue, le réseau qui joue et l'étalon

Le but (C-0018, C-0019) : le meilleur Elo possible, sans cible, à toutes les cadences classiques ; le cap se juge donc au rythme. F-0011 : la force absolue sur la liste CCRL 40/15 et sa date ; F-0007 : le réseau qui joue et son gain sur le précédent ; F-0015 : ce que vaut un doublement du temps, pour convertir un gain de vitesse en Elo. Une force absolue ancienne, ou un réseau qui joue depuis longtemps, dit un rythme qui ralentit.

La sortie de `python3 .socle/socle show F-0011 F-0007 F-0015` :

````
```text
--- F-0011@fd002583 (memory/canonical.md:100) ---
## F-0011 — La force absolue estimée du moteur sur la liste CCRL 40/15 : 3 455 ± 18, quatre adversaires d'accord, au 12 déc. 2026

> statut : mesuré · preuve : J-2026-12-12-Y, J-2026-12-12-D, J-2026-12-03-G, J-2026-12-01-U, J-2026-12-01-R, J-2026-12-01-H, J-2026-11-18-D, J-2026-11-18-AE · source : `classes.yml`, dix-huit jobs du 12 déc., l'étalonnage du 3 ; `force.yml`, run 46491850378 · date : 2026-12-12

Liste 40/15 de la CCRL, 1 CPU, N10r16h512 au premier `θ` (`32041a7`),
en AVX2, banc vérifié (D-0054) : livre `8moves_v3`, tables aux
adversaires. Quatre adversaires **d'accord** (p =
0,56) : Willow **3 448 ± 32** (74 parties), akimbo **3 464 ± 39**
(76), Texel **3 445 ± 29** (80), Stockfish 19 **3 483 ± 49** (48) ;
combinés, **3 455 ± 18**. **La règle** (D-0051) : un chiffre absolu ne
vaut qu'à moins de ~100 de l'estimation. Le banc retrouve la liste
(biais +32 ± 40) : rien de retranché. **Les séries
d'avant**, sur `tools/book.epd`, qui tassait les écarts (× 0,64),
ne se comparent qu'en le disant (D-0053) : celle du 1er déc.
(N10r10h512) rendait 3 452, 3 416, 3 485 et 3 478, en désaccord ;
seul Texel s'en sépare, à la limite. Le second `θ` n'y est pas.
Stockfish 16 bridé à 3190 : ~3 250 ± 18 (F-0012).
--- F-0007@86ee1042 (memory/canonical.md:20) ---
## F-0007 — L'évaluation qui joue est le réseau embarqué N10r16h512, depuis le 12 déc. 2026

> statut : mesuré · preuve : fichier:engine/src/nnue.rs, J-2026-12-11-L, J-2026-12-12-A · source : ses deux matchs contre N10r10h512, `match.yml`, seize jobs · date : 2026-12-12

Le binaire embarque `reseaux/n10r16h512-768x16hm-512-s8-800.bin`
(constante `EMBEDDED` d'`engine/src/nnue.rs`) : `(768 × 16 → 512) × 2 →
1`, seize seaux de roi en miroir, huit seaux de sortie, appris sur les
16,81 G positions des n° 21 et 22 à la recette de N10r10h512, qu'il a
battu de +2,81 ± 2,20 Elo sur 22 400 parties à `8+0,08`, au facteur
2,85, son coût par nœud compris (J-2026-12-11-L). L'évaluation faite
main reste (`EvalFile <none>`) : c'est elle qu'évaluent le banc et les
tests de recherche, pas celle qui joue. Ses prédécesseurs :
J-2026-11-30-C, J-2026-11-18-CL, J-2026-11-17-N.
--- F-0015@53b952b5 (memory/canonical.md:175) ---
## F-0015 — Doubler le temps vaut +107,7 ± 8,2 Elo et +1,38 ± 0,28 pli à 8+0,08 : un pli vaut 60 à 105 Elo

> statut : mesuré · preuve : J-2026-11-18-T, J-2026-09-22-F · source : l'étalon du 24 sept. 2026, `16+0,16` contre `8+0,08`, deux matchs sur runner et une sonde des plis ; `CLAUDE.md`, « Ce qui compte comme preuve », jusqu'au 23 nov. 2026 · date : 2026-09-24

L'unité commune des chantiers est le pli : un gain de vitesse ou de temps
s'y convertit, 1,36 pli par doublement de temps en conteneur, stable sur
quatre doublements (J-2026-09-22-F). L'étalon les convertit en Elo :
`16+0,16` contre `8+0,08`, exactement un doublement, rend +107,7 ± 8,2 Elo
et +1,38 ± 0,28 pli, soit 60 à 105 Elo par pli, bornes croisées.
L'incertitude vient presque toute des plis (± 20 %). Le binaire de base et
le livre de 500 d'alors : un étalon d'avant le 6 oct. 2026 (ADR-0031).
```
````text

### Les verdicts mesurés, du plus ancien au plus récent

Les titres des entrées du journal qui portent une mesure avec son intervalle (± à 95 %), hors archives, les vingt dernières par date. Chaque verdict est relatif à sa référence (le moteur d'avant), presque tous à 8+0,08 : ils ne s'additionnent pas en une force absolue, ils disent le rythme des gains et ce qui a été tenté. Quelques lignes ne sont pas des Elo (un taux, un étalonnage) : leur titre le dit.

La sortie de `grep -hE "^## J-[0-9]{4}-[0-9]{2}-[0-9]{2}-[A-Z]+ — .*[0-9],[0-9]+ ± [0-9]+,[0-9]+" memory/journal/*.md | grep -v "Archive de" | awk '{split($2,a,"-"); printf "%s-%s-%s %02d %s\t%s\n", a[2],a[3],a[4], length(a[5]), a[5], $0}' | sort | cut -f2 | tail -n 20` :

````
```text
## J-2026-10-14-A — N° 17 tranché : N5l embarqué (+30,29 ± 3,95) ; les seaux de roi régressent ; le facteur des marges séparé de la faite main
## J-2026-10-21-B — N8tw50 embarqué (+17,91 ± 3,40 contre N7p4), PR #208 ; N7p4w50 ne s'en sépare pas ; l'écran du pas mesuré hors match ; (e) vague 2 relevée, vague 3 en vol ; C13 de N7p4 à 3 141
## J-2026-10-21-D — N8nw50 : l'étiqueteur paie encore (+12,76 ± 3,45) ; match direct N8nw50 contre N8tw50 ; (e) vague 3 relevée, vague 4 en vol ; balayage 163 ; C13 de N8tw50s800 à 3 127 ; PR #209
## J-2026-10-21-E — N8nw50 contre N8tw50 : les données de N5l diluent (+5,18 ± 3,32) ; N8nw50s800 le prochain candidat ; (e) vague 4 relevée, vague 5 en vol
## J-2026-10-22-F — N9w50s800 embarqué (+5,18 ± 3,29) ; E10w50 et E5vw50 en match ; leur perte tenue à l'écart
## J-2026-10-29-D — Relève de 9 h 30 : N9y24s800 −4,37 ± 3,37, C2c close
## J-2026-11-04-E — Relève de 18 h 25 : C71 (C63 + C67) +16,02 ± 3,17, FUSIONNÉ — la phase 4 est close ; C72 à C74 en vol
## J-2026-11-05-B — Relève de 7 h : C74 complet à huit jobs, +1,61 ± 2,23 ; le balayage de contrôle à 47, la garde de la racine enfin testée
## J-2026-11-29-D — Le verdict de N10r10h512 contre N10h512 : +9,62 ± 3,22 à 8+0,08 sur 11 200 parties, homogène ; N10r10h512 passe devant
## J-2026-11-30-C — Le verdict de N10r10h512 contre N9w50s800 : +48,90 ± 3,32 à 8+0,08 sur 11 200 parties, homogène ; gain démontré, N10r10h512 embarqué
## J-2026-11-30-P — La relève de T-0018 et T-0019 : +42,59 ± 8,28 à 60+0,6 contre N9w50s800 ; ~3 414 ± 38 sur la liste CCRL 40/15, au-dessus de l'attendu
## J-2026-12-02-W — Les runs d'essai de T-0030 : 8moves_v3 rend 55,1 ± 3,6 % aux blancs, tools/book.epd 60,6 ± 4,5 % à 10+0,1 ; le critère écrit avant se déclenche, le choix rejugé et gardé
## J-2026-12-03-B — Le verdict du θ SPSA contre main : +10,15 ± 1,75 à 8+0,08 sur 33 600 parties, homogène ; gain démontré, la demande sur les tests posée avant son entrée
## J-2026-12-03-G — L'étalonnage Mr Bob contre Demolito relevé sur 8moves_v3 : +190,85 ± 36,68, biais +32 ± 40 ; le banc retrouve la liste, le livre déplaçait l'écart de +89 ± 47
## J-2026-12-05-E — T-0043 relevé : le sondage Syzygy refusé par son critère — un job sous zéro (−6,70 ± 6,05), l'ensemble −2,64 ± 2,99 à 8+0,08 sur 11 200 parties ; la révocation reste, B-0058 clos mesuré, refusé
## J-2026-12-11-L — Le verdict de B-0020 à 8+0,08 : N10r16h512 au facteur 2,85 passe, +2,81 ± 2,20 sur 22 400 parties ; au facteur 3,62, non, +0,90 ± 2,23 ; le candidat A embarqué après son crible, lancé
## J-2026-12-12-N — Le verdict du θ de la deuxième campagne SPSA contre main : +2,11 ± 1,73 à 8+0,08 sur 33 600 parties, homogène, aucun job contraire — gain démontré ; son entrée attend la demande sur les tests qu'il fait tomber (T-0056)
## J-2026-12-14-N — T-0050 : 1 250 nœuds battent 2 500, +5,46 ± 3,23 à 8+0,08 ; 1 250 pour les tranches suivantes
## J-2026-12-18-C — T-0079, le verdict : la recette en étapes bat la décroissance en cosinus, +4,59 ± 3,33 Elo à 8+0,08 sur 11 200 parties ; elle devient celle des réseaux suivants
## J-2026-12-18-Y — L-0048, les deux matchs de n10r16h512l relevés : −65,9 ± 4,7 à temps égal (T-0082), +18,7 ± 3,3 à temps compensé (T-0081) ; perdant à temps égal, gagnant à temps compensé — il ne s'embarque pas, l'axe continue par l'inférence (B-0140)
```
````text

3. L'entrée du journal de la revue de cap, en entier

## J-2026-12-21-T — Revue de cap : la première, sur tout l'historique ; trois suggestions, leurs preuves vérifiées

> type : revue · revue-de-cap : L-0053 · ref : B-0143, B-0065, D-0021, JA-0009, D-0080, B-0121, B-0108, B-0021, B-0140, B-0117, B-0022, D-0086, D-0089, J-2026-12-21-S

**La revue** (skill `socle-direction-review`), sur la validation de Théo
(J-2026-12-21-S) : la première de chess, la fenêtre étant tout
l'historique, 52 lots clos. Le dossier de `socle direction`, avec les
deux entrées de l'adaptateur (D-0092), remis en entier à un relecteur
sans contexte, sous-agent sur Opus, en lecture seule : 197 319 jetons,
56 outils, 8 min 34 s ; le coût en dollars n'est pas rendu.

**La convergence**, en tête : 291 entrées ouvertes pendant la fenêtre
contre 221 closes, soit 70 ouvertes aujourd'hui. Les besoins
convergeaient du 23 nov. au 13 déc. ; la semaine du 14 déc. en ouvre 36
et en clôt 11 : 29 des 62 besoins ouverts datent du 14 déc. ou après,
des relevés de techniques et du processus. Le relecteur a lu « 291 »
juste ; le constat 29 des retours au socle reste.

**Suggestion 1 — mener B-0065, et donner à la réserve des déclencheurs
qui arrivent.** 34 besoins en réserve, dont 17 derrière « B-0065 la
tranche avant tout rang » ; la condition de B-0065, « il se mène quand
aucun jalon ouvert n'a de besoin prêt », n'arrive jamais (B-0121, de
JA-0009, est prêt) ; ouvert depuis le 18 nov., cité 24 fois au journal.
Le tri revient à l'agent (D-0021). B-0055, un banc au réseau, attend
derrière lui alors qu'`AGENTS.md` l'attend.

**Suggestion 2 — faire avancer JA-0009 de front pour de vrai, à
commencer pendant le match en cours.** Depuis D-0080 (15 déc.), dix-sept
lots : treize de JA-0004, un de JA-0009 (L-0052, à arbre identique),
trois de processus ; dix-huit commits sous `engine/src` depuis le
14 déc., quinze pour l'inférence du réseau à couches, trois pour le
préchargement, aucun pour une technique de recherche. Proposé : une
règle d'allocation (chaque lot lancé pendant une attente de JA-0004 est
de JA-0009, ou ils alternent), B-0121 puis l'écran de B-0108 tout de
suite ; l'ordre avec T-0090 revient à Théo (D-0089).

**Suggestion 3 — demander à Théo d'arrêter l'axe des couches sur h512
(B-0021).** n10r16h512l : −65,9 ± 4,7 à temps égal au rapport 0,484,
+18,7 ± 3,3 à temps compensé (× 2,07) ; après B-0140, 0,559. Interpolé
entre les deux matchs (~81 Elo par doublement à cette base) : ≈ −49 à
0,559, l'équilibre vers 0,85, encore × 1,52 à trouver quand les deux
leviers ont rendu × 1,155 ; aucun levier suivant au backlog. Proposé :
clore B-0021 arrêté, avec une condition de réouverture (un levier
mesuré qui porte le rapport au-dessus de ~0,8), et retirer
`après : B-0021` de B-0117 et B-0022 ; une décision de Théo (D-0080,
D-0086).

**La vérification**, chaque preuve relancée : tiennent les 34 et 17 de
la réserve (`grep` sur la ligne de statut), le texte de la condition de
B-0065, B-0121 sans `après`, la date et les 24 mentions de B-0065 ; les
dix-huit commits sous `engine/src` depuis le 14 déc. et leurs sujets ;
les dix-sept lots et leurs besoins ; « +3 à +20 » et « ~80 lignes » de
B-0108 ; 0,484 (J-2026-12-18-S) et 0,559 ; « même gratuits » dans
B-0140 ; l'arithmétique de l'interpolation. **Aucune suggestion ne
tombe.** Une nuance à la deuxième : « aucune technique de recherche
neuve depuis C74 » est exact, mais les deux campagnes SPSA de réglages
de recherche ont rendu +10,15 ± 1,75 (3 déc.) et +2,11 ± 1,73
(12 déc.) ; le rythme d'Elo est nul depuis le 12 déc., ce qui tient.

**Ce qu'il a regardé sans rien trouver** : les boucles (aucun besoin
rouvert, aucune tâche déplacée, hors B-0021 → B-0140 → B-0021) ;
`ui/`, un commit depuis le 9 nov., conforme à ADR-0027 ; le coût du
processus, laissé à JA-0011 (D-0089), avec une base pour T-0090 : 64,6 %
des commits hors fusions depuis le 11 nov. ne touchent que la mémoire,
8,3 % le moteur ; les cadences, chaque réseau embarqué ayant son
contrôle à `60+0,6` et sa série de force.

4. Tes réponses aux suggestions, consignées en D-0093

Suggestion 1 : tu conseilles monter la priorité ou abandonner ? Si tu recommande la montee de priorité valider, si tu recommandes abandonner explique mieux avant de faire quoi que ce soit

Suggestion 2 valider

Suggestion 3 valider

(Réponse de l'agent sur la 1 : il recommande de monter la priorité, mener le tri de B-0065, pas d'abandonner ; elle vaut donc « valider ».)

5. Ce qui a gêné pendant la revue

Ce qui a gêné pendant la revue de cap de chess (21 déc. 2026, première revue, socle 0.2.0 jusqu'à 2026-12-21-d) :

1. « Le but écrit » ne nomme pas les consignes. Le dossier liste AGENTS.md (avant la section du socle), memory/canonical.md et les jalons ouverts, mais pas memory/directives.md, où vit le but de chess tel que Théo l'a écrit : C-0018 (« le meilleur Elo possible, sans plancher ») et C-0019 (toutes les cadences classiques). Le relecteur ne l'a eu que parce que le `about` de la première entrée de l'adaptateur le cite. Proposé : que « Le but écrit » nomme aussi les consignes en vigueur, ou une clé de l'adaptateur qui désigne le fichier du but.

2. La part calculée, à la première revue, se compare à une mémoire vide, et deux lignes trompent : « entrées ouvertes : 291 » compte toutes les entrées ouvertes pendant la fenêtre (220 faites + 1 abandonnée + 70 encore ouvertes), quand l'état en dit 68 ouvertes (constat 29) ; et « réserve : sortis 0 » alors que des besoins en sont sortis (B-0117 par D-0080, B-0140 le 18 déc.), relevé par le relecteur lui-même. Il les a lues juste en recomptant, ce qui lui a coûté des appels.

3. Le coût n'est pas mesurable séparément. La fenêtre de cinq heures est passée de 66 % (16 h 02) à 90 % (16 h 18), relecteur et session mêlés ; le relecteur seul : 197 319 jetons, 56 outils, 8 min 34 s, le coût en dollars non rendu par l'outil. Le skill demande « les jetons et le coût » à l'entrée du journal : seuls les jetons du sous-agent se lisent.

4. Le modèle du relecteur se lit dans un autre skill (« celui du relecteur du skill socle-review »), qui renvoie lui-même à socle-request : deux lectures pour une ligne. Gêne légère.

6. Les constats 26 à 29 de .socle/retours.md, en entier

26. (21 déc. 2026) Faire entrer un fichier protégé que l'humain a
    commité lui-même n'a pas de chemin. Théo a déclaré les entrées de la
    revue de cap dans `.socle/adapter.toml` par l'éditeur web de GitHub,
    qui a ouvert une branche à lui (`main` protégée) ; `socle approve`
    demande un terminal, qu'il n'a pas sur téléphone. Il a fallu une
    quinzaine d'appels : `socle new request --protected` a refusé de
    lister le fichier (il ne voit que les changements non commités), et
    la ligne s'est écrite à la main ; le hook a refusé
    `git restore --source=HEAD --staged --worktree` de l'adaptateur, cité
    par la demande en attente, pendant que git refusait la fusion avec ce
    fichier indexé, chaque voie bloquée par l'autre ; le hook avant
    commit refusait la fusion tant que la demande n'était pas poussée,
    puis encore dans une copie de travail détachée, `commit_pousse` n'y
    trouvant aucune branche suivie, jusqu'à une branche locale qui suit
    la branche poussée. Proposé : `--protected` qui prend un commit ou
    une branche (`--from <ref>`), et le chemin de « l'humain a commité
    lui-même » écrit dans le skill `socle-update` ou `socle-request`.

27. (21 déc. 2026) La session programmée se crée sur la branche de
    travail (`source_revision`, skill `socle-handoff`), que la fusion par
    l'agent supprime. Programmée avant que la fusion de #420 attende la
    réponse de Théo à D-0091, puis la fusion faite, la session de 20 h 05
    pointait vers une branche disparue : il a fallu l'archiver, supprimer
    sa tâche et la recréer sur `main`. La garde place de toute façon la
    session neuve sur la bonne référence (« se placer sur origin/… ») :
    créer toujours sur la branche par défaut ne casserait plus. Proposé :
    `source_revision` toujours la branche par défaut.

28. (21 déc. 2026) Chaque commit poussé après la passation la fait
    récrire (`handoff write`), avec l'utilisation des deux fenêtres à
    relire, quand la session continue de répondre à l'humain : trois
    fois dans la session du 21 déc. après-midi, chaque fois pour changer
    une ligne de « Ce qui attend ». Proposé : une réécriture qui reprend
    le départ et l'utilisation de la précédente quand seul ce qui attend
    change.

29. (21 déc. 2026) Le dossier de la revue de cap écrit « entrées
    ouvertes : 291 », qui compte toutes les entrées ouvertes pendant la
    fenêtre (220 faites, 1 abandonnée, 70 encore ouvertes), quand l'état
    en dit 68 ouvertes. Le relecteur juge la convergence sur cette ligne
    d'abord, et elle se lit « 291 ouvertes contre 221 closes ». Proposé :
    « ouvertes pendant la fenêtre : 291, dont 70 encore ouvertes ».

7. Le retour sur le nombre de besoins ouverts erroné, à part : c'est le constat 29 ci-dessus, complété du point 2 de ce qui a gêné. En une ligne à transmettre :

Le dossier de la revue de cap, à la première revue (comparée à une mémoire vide), écrit « entrées ouvertes : 291 » : ce sont toutes les entrées ouvertes pendant la fenêtre (220 faites + 1 abandonnée + 70 encore ouvertes), quand l'état en dit 68 ouvertes ; il écrit aussi « réserve : sortis 0 » alors que des besoins en sont sortis (B-0117 par D-0080, B-0140 le 18 déc.). Proposé : « ouvertes pendant la fenêtre : 291, dont 70 encore ouvertes », et la réserve comptée depuis l'historique des fichiers plutôt que contre une mémoire vide.
````

## Le tri de la revue et des constats

- **B-0466 est satisfait.** La revue s'est tenue au rythme par défaut,
  sur une part calculée et sur les deux entrées propres, arrivées au
  relecteur avec la sortie de leur commande. Sa suggestion 3 repose sur
  elles : les deux verdicts de n10r16h512l et l'interpolation par
  doublement de temps, contre le but écrit. Théo a retenu les trois
  suggestions (sa décision D-0093, chez chess).
- **Le but dans les consignes** (la gêne 1) : entre dans JA-0006, B-0481.
- **La part calculée** (la gêne 2 et le constat 29) : entre dans JA-0006,
  B-0482.
- **Le fichier protégé commité par l'humain** (le constat 26) : entre dans
  JA-0006, B-0483. C'est le chemin que l'atelier avait indiqué à Théo.
- **La session programmée sur une branche supprimée** (le constat 27) :
  entre dans JA-0006, B-0484.
- **La passation récrite à chaque commit** (le constat 28) : entre dans
  JA-0006, B-0485.
- **Le coût de la revue** (la gêne 3) : le skill demande « les jetons et
  le coût », et seuls les jetons du relecteur se lisent à part ; chess a
  donné ces jetons et les points de la fenêtre, avant et après, comme
  l'atelier. Écarté ; il revient s'il gêne une mesure.
- **Le modèle du relecteur lu dans un autre skill** (la gêne 4) : deux
  lectures pour une ligne, gêne légère selon chess. Écarté.
- **Le constat 16, revu** : un refus de plus, corrigé en un appel par
  l'empreinte que le message donne ; le refus est la preuve de lecture
  d'une consigne. Écarté à nouveau ; il revient s'il coûte plus.
