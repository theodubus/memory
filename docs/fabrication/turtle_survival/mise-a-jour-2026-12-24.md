# La mise à jour de turtle_survival du 24 décembre 2026, et son tri

Théo a collé ce compte rendu dans la conversation de l'atelier
(J-2026-12-24-D). Le texte est celui de turtle_survival, tel quel, dans un bloc :
ses chemins et ses identifiants sont ceux de turtle_survival.

````text
MISE À JOUR DU SOCLE — turtle_survival, 24 décembre 2026

mise à jour : moteur 0.3.0 (dernière note 2026-12-22-j) → 0.3.3 (dernière note 2026-12-23-p)

Notes : 19 reçues, aucune ne demande de geste.

Fichiers protégés changés : 66
- .claude/settings.json (fusion par l'agent autorisée d'avance)
- .github/workflows/socle.yml
- skills socle-handoff et socle-update ; socle-private-memory supprimé
- .socle/engine.lock et 61 fichiers de .socle/engine/socle/
Inchangés : politique, garde-fous, adaptateur, CODEOWNERS.
Aucun adaptateur Python posé.

Refus du hook : 1
- cat … > "$F", avec F=$(ls memory/requests/D-0164*.md) : chemin que
  le hook ne sait pas développer. Écrit en toutes lettres, il passe.

Ce qui a gêné : rien d'autre, aucun retour neuf.

Gênes notées ici et corrigées par cette mise à jour :
- une mise à jour jamais poussée ne pouvait pas se défaire (2026-12-22-m)
- un échec déjà dit bloquait chaque fin de tour (2026-12-22-n)

AUTRES GÊNES ENCORE D'ACTUALITÉ EN 0.3.3

1. La garde refuse une reprise si une mise à jour du socle a été
   fusionnée dans main pendant que la passation attendait (21/12).
   Rejoué en 0.3.3 : « une autre session travaille sur le projet ».
   Correctif : pour un commit déjà dans la branche par défaut, dire de
   la fusionner dans la branche de la passation au lieu de refuser.

2. Une session enfle sans avertissement (24/12) : de 85 000 à 700 000
   jetons en un lot, avec environ 90 images regardées. L'alerte n'arrive
   qu'en fin de tour, et rien ne rappelle de déléguer.
   Correctif : que « socle start » demande qui fait chaque tâche,
   alerter plus tôt, et compter une image comme un long fichier.

3. Chaque push d'une branche qui a sa pull request lance deux fois la CI
   (16/12). Revu avec le nouveau workflow sur c2d78b8 : un « push » et un
   « pull_request ». La note 2026-12-22-s n'annule que les push plus
   anciens ; son groupe diffère entre la branche et la pull request.
   Correctif : ne lancer « push » que sur la branche par défaut.

4. Un script en ligne qui écrit la mémoire est refusé dès que son texte
   cite « python3 .socle/socle … » (8/12). Rejoué en 0.3.3.
   Correctif : ne pas compter cette commande citée comme un chemin écrit.

5. Un geste demandé par une note, poussé avec la demande donc avant le
   moteur nouveau, fait échouer la CI (22/12). Lu, pas rejoué : aucune
   note ne demandait de geste cette fois.
   Correctif : que l'installeur ou socle-update dise de le commiter avec
   les fichiers protégés.

6. L'installeur ne dit pas la fenêtre de compactage qu'il pose, seulement
   celle qu'il garde (8/12). Lu dans le code, pas rejoué.
   Correctif : une ligne qui la dit, avec les modèles concernés.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier. Le dépôt de
turtle_survival n'a pas été lu.

1. **La reprise refusée après une mise à jour fusionnée** : fondé, lu dans le
   code. Elle arrive chaque fois que Théo met le socle à jour entre deux sessions
   d'un lot. Le correctif proposé, accepter tout commit de la branche par défaut,
   laisserait aussi passer un lot déjà fait par une autre session : la garde
   regardera si le lot y a bougé. Entre dans JA-0006 (B-0525).
2. **La session qui enfle** : fondé. L'alerte de la fin de tour arrive trop tard
   pour un lot mené d'un seul tour. Un avertissement au commit et une phrase du
   skill ; la question ajoutée à `socle start` est écartée. Entre dans JA-0006
   (B-0526).
3. **La CI lancée deux fois** : fondé, déjà vu chez Alarme, et resté après B-0508.
   Un projet privé la paie en minutes. Entre dans JA-0006 (B-0524) ; il change
   une valeur attendue, que Théo doit valider.
4. **Le script en ligne qui cite la commande du socle** : le refus du 8 décembre,
   rejoué, pas revu. Il coûte un appel, et dit sa voie, l'outil d'écriture. Le
   hook ne change que pour un refus qui a bloqué un vrai travail
   (ADR-0098@3081a5ed) : écarté de nouveau.
5. **Le geste d'une note poussé trop tôt** : sans conséquence, la CI étant rouge
   de toute façon à ce moment. Une phrase dans le skill `socle-update` (T-0394).
6. **La fenêtre de compactage que l'installeur ne dit pas** : écarté comme le
   8 décembre. Elle ne se pose qu'une fois par projet, se lit dans la pull
   request, et rien n'en dépend.

Le refus du hook est le comportement voulu : un chemin qu'il ne sait pas lire,
et une voie qui coûte un appel.
