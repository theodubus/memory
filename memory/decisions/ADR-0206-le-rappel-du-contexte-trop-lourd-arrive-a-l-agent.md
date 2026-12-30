<!-- socle: couche=decisions zone=publique -->
# ADR-0206 — Le rappel du contexte trop lourd arrive à l'agent avec le résultat de son commit, par le hook avant outil, une fois par palier de 125 000 jetons ; le hook avant commit ne dit que ce que l'autre n'a pas dit (complète ADR-0186)

> statut : acceptée · date : 2026-12-30 · source : B-0561@189e6c93, T-0436@2371e9c4, ADR-0186@7e7739b7, ADR-0140@ef24a788, ADR-0098@3081a5ed, F-0028@684b0cc1, F-0029@9d18bda8, J-2026-12-30-A@94334082 · lu : decisions@f521c32e

## Contexte

Depuis ADR-0186@7e7739b7, le hook avant commit dit le contexte à chaque commit, sur la sortie du commit. 3D-chess (issue 248) a pourtant mené un tour de 71 minutes, trois commits compris, jusqu'à
720 771 jetons sans que son agent y pense. Dans une autre session du même projet, lue le 30 décembre, l'agent a reçu la ligne à 350 725 jetons, puis l'a ôtée de la sortie de tous
ses commits suivants : `git commit … 2>&1 | grep -v "^socle — la conv" | tail -15`. Répétée sans rien de neuf, elle est un bruit ; dans la sortie d'une commande, l'agent la coupe à son gré.
C'est la preuve d'usage qu'ADR-0098@3081a5ed demande pour toucher au hook de l'agent ; rien n'y est refusé de plus.

## Décision

1. **Le hook avant outil joint le rappel au résultat d'un appel qui lance un `git commit`** (`additionalContext`, F-0028@684b0cc1). La commande de l'agent ne peut ni le couper ni le filtrer.
2. **Une fois par palier** : au passage du seuil d'ADR-0140@ef24a788, puis quand le contexte a changé de 125 000 jetons depuis le dernier rappel. À 40 appels par tour de travail, c'est
   5 millions de jetons relus de plus, le prix d'un changement de session. Un compactage, qui le fait retomber d'autant, ouvre un rappel neuf.
3. **La trace des hooks garde la taille dite**, par session.
4. **L'appel d'un sous-agent ne reçoit rien et n'use aucun palier** : `agent_id` le distingue (F-0029@9d18bda8), ce que le hook avant commit ne sait pas faire.
5. **Le hook avant commit garde sa ligne, sauf si le hook avant outil a déjà parlé à ce palier** : elle reste pour un commit que l'autre ne reconnaît pas, lancé par un script.

Écartés : ne le dire qu'à la clôture d'un lot, qui peut passer plusieurs paliers avant elle ; à chaque appel d'outil, où la tâche en cours ne peut pas s'arrêter ; refuser le commit suivant, ce
qui bloquerait un vrai travail pour un coût.

## Conséquences

Une conversation qui commite depuis un autre worktree reçoit aussi le rappel, ce qu'ADR-0186 ne faisait pas. Un agent qui ne commite pas ne l'a toujours qu'à la fin du tour. Se défait en
retirant l'appel de `contexte_a_rendre` dans `pre_tool_use` : le hook avant commit redit alors sa ligne à chaque commit.
