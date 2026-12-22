# La mise à jour de JustCook du 22 décembre 2026 au soir, et son tri

Théo a collé ce compte rendu dans la conversation de l'atelier
(J-2026-12-22-AM). Le texte est celui de JustCook, tel quel, dans un bloc : ses
chemins et ses identifiants sont ceux de JustCook.

````text
Compte rendu de la mise à jour du socle, projet JustCook

« mise à jour : moteur 0.2.0 (dernière note 2026-12-22-b) → 0.3.0 (dernière note 2026-12-22-j) »

La copie vient du commit fcc7aba du dépôt public et lui est identique ; l'ancienne correspondait à 9282040.

Notes reçues

Une note imprimée en entier : 2026-12-22-i — Le trou de gabarit d'une entrée déjà poussée se remplit ou se retire

memoire.gabarit refusait une entrée laissée au gabarit de socle new tant que la branche par défaut ne la connaissait pas, et memoire.ajout-seul interdisait de la corriger dès que sa branche était poussée : un projet qui en avait une ne pouvait plus rien pousser. Dans une entrée du journal, une décision, une consigne ou un fait, ce que le gabarit avait laissé à remplir peut maintenant se remplacer ou se retirer après coup ; tout autre texte reste en ajout seul.

À faire : dans une entrée que memoire.gabarit refuse, même déjà poussée, remplir ce trou, ou le retirer si le vrai texte est à côté.

Fait : rien à remplir, le contrôle ne refuse aucune entrée.

Sept notes imprimées par leur titre, « À faire : rien », lues en entier ; aucune n'a rien fait faire :

• j : le socle a des versions numérotées, et l'état dit quand la suivante vaut la peine
• h : une entrée nouvelle de la mémoire laissée au gabarit est refusée
• g : « manuel » ou « auto », demandé une fois, ne change plus le mode de passation
• f : un garde-fou assoupli se pousse sous sa demande en attente, la CI le refusant jusqu'à la réponse
• e : les hooks git jugent avec les garde-fous de ce qui part
• d : l'agent corrige lui-même le titre et la description de sa pull request
• c : une session cloud ouverte sans passation archive aussi les sessions terminées du projet

Fichiers protégés changés : 24

• .claude/skills/ : socle-handoff/SKILL.md, socle-update/SKILL.md
• .socle/engine.lock
• .socle/engine/socle/, textes : CHANGES.en.md, CHANGES.md, FORMAT.md, HELP.en.md, HELP.md
• .socle/engine/socle/, code : __init__.py, checks_memory.py, checks_ratchet.py, cli.py, config.py, handoff.py, hooks.py, installer.py, messages_en.py, selftest.py, state.py, et versions.py, nouveau
• .socle/engine/socle/templates/skills/ : SKILL.md et SKILL.en.md de socle-handoff et de socle-update

La politique, les garde-fous et les adaptateurs n'ont pas changé.

Refus du hook : 3

1. Avant commit, memoire.lectures. Le titre d'une entrée du journal citait C-0007 sans son empreinte. Corrigé, puis recommité.
git add -A && git commit -q -F -
2. Avant commande, « remise en état d'un fichier protégé ». Je voulais défaire un commit local, pas encore poussé, pour corriger D-0051 avant lui. Rien n'a été exécuté, et je n'ai pas cherché à contourner.
git reset -q --soft HEAD~1 && git restore --staged . && git log -1 --format=%h && git status --short | wc -l
3. Avant commit, protege.fichiers. La demande corrigée n'était plus celle qui était poussée, donc les 24 fichiers se retrouvaient sans demande. J'ai remis D-0051 telle quelle.
git add memory/requests/D-0051-*.md && git commit -q -F - && git push

Ce qui a gêné

• prune-branches contre C-0007. Les étapes de reprise demandent toujours cette commande sans voir la consigne qui l'interdit. Je l'ai lancée, c'est mon erreur. Le hook l'a laissée passer ; seul GitHub a refusé (403), et rien n'a été supprimé.
• Une demande ne se corrige plus une fois les fichiers protégés commités (refus 2 et 3). D-0051 donne donc encore pour supposé que l'app se compile, alors que je l'ai vérifié ensuite.
• Le réseau. L'environnement par défaut bloquait dl.google.com. Sans lui, l'app ne se compile pas, et le hook de push aurait refusé les fichiers du socle. L'environnement « JustCook » l'a réglé.
• Fausse alerte Kotlin. L'installeur dit que les commandes ne servent pas un module multiplateforme, sans voir que la racine de Gradle définit test et testClasses pour tous les modules.
• Réglages « absents ». Il en signale quatre dans les garde-fous, alors que le moteur applique déjà leurs valeurs par défaut.
• Dernière entrée du journal fausse. L'état trie les identifiants comme du texte et place « Z » après « AD ».
• Tests creux. Le contrôle n'a pas changé : il s'arrête toujours à la première ligne vide d'un test Kotlin écrit = bloc { … }.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier
(J-2026-12-22-AO). Le dépôt de JustCook n'a pas été lu (C-0011@2c259378).

1. **`prune-branches` contre une consigne** : fondé. La politique a un réglage
   qui coupe cette suppression (`[irreversible] prune_branches`), la commande
   lui obéit, mais les étapes de la reprise ne le lisent pas. Entre dans JA-0006
   (B-0511). Une consigne en toutes lettres, le socle ne la comprend pas : Théo
   pose le réglage chez JustCook.
2. **Une demande qui ne se corrige plus** : rejoint B-0503. Le refus de défaire
   est le même, mais sur une demande déjà poussée, que T-0356 ne couvre pas : à
   regarder dans le lot.
3. **Le réseau** : l'environnement de JustCook, réglé. Écarté.
4. **La fausse alerte Kotlin** : l'installeur ne reconnaît que les commandes
   d'une copie de l'adaptateur, pas une tâche que la racine de Gradle définit
   elle-même. Il avertit sans bloquer, et l'agent a vu seul que c'était à tort.
   Écarté ; revient s'il coûte davantage.
5. **Les réglages « absents »** : la ligne dit de les déclarer « s'ils servent
   au projet ». Chess l'avait relevée aussi, même réponse. Écarté.
6. **La dernière entrée du journal** : fondé, vu ici le même soir. Entre dans
   JA-0006 (B-0510).
7. **Les tests creux** : fondé, rejoué ici. Un test Kotlin valide est refusé
   pour ses lignes vides. Entre dans JA-0006 (B-0509).

Les trois refus du hook : le premier était fondé ; les deux autres sont ceux du
point 2.
