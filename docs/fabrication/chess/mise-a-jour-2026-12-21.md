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
- **Les constats 26 à 29** : à recevoir, puis à trier.

Rien n'entre au backlog sur ce compte rendu seul.
