<!-- socle: couche=decisions zone=publique -->
# ADR-0199 — Le hook autorise lui-même la fusion par l'agent de sa pull request, en mode automatique, quand GitHub dit tous les contrôles de son commit réussis (amende ADR-0166)

> statut : acceptée · date : 2026-12-26 · validation : D-0385@8e38c577 · source : B-0544@347673a7, T-0415@b324d884, ADR-0166@011a5b4e, ADR-0126@5547db05, ADR-0198@9c275544, ADR-0124@2dc00192, ADR-0098@3081a5ed, J-2026-12-26-F@b2718e2b · lu : decisions@3911bc57

## Contexte

Sous une politique qui permet la fusion à l'agent, le juge du mode automatique de Claude Code la refuse encore parfois
dans une session où l'humain n'a rien écrit, et la session s'arrête là : trois fois ici, deux fois chez turtle_survival
(B-0544@347673a7). La règle d'autorisation d'ADR-0166@011a5b4e n'est pas lue en session cloud. Restait la voie qu'elle gardait en
réserve, un « autorisé » rendu par le hook du dépôt. Elle retire une vérification de Claude Code : Théo l'a validée (D-0385), puis
a accepté dans Claude Code l'écriture de son code, que le mode automatique avait refusée à l'agent (J-2026-12-26-F).

## Décision

1. **Quand.** Le hook avant outil rend « autorisé » pour un seul appel, la fusion que `fusion_par_l_api` laisse passer (ADR-0126@5547db05,
   ADR-0198@9c275544), si tout ceci est vrai : la session est en mode automatique ; la commande est, en entier, la forme du guide, au
   plus suivie de `-f merge_method=…` ; l'appel ne porte aucun autre réglage ; GitHub dit tous les contrôles du commit réussis.
2. **« Tous les contrôles réussis »** se lit en trois réponses : au moins un travail, chacun fini et réussi ; chaque suite de
   contrôles finie et réussie, parce qu'un travail qui en attend un autre n'existe pas encore ; aucun statut externe qui ne soit
   réussi. La suite vide qu'une application installée laisse en attente pour toujours ne compte pas. Un travail sauté n'est pas
   réussi : la validation dit « finis et réussis ».
3. **Au moindre doute, le silence**, jamais un refus : Claude Code juge comme sans le hook. De même hors du mode automatique, où
   l'humain a choisi de décider.
4. **La trace** garde chaque autorisation (`Autorisation`), pour que l'humain puisse les relire.
5. **Python 3.14, dans ce dépôt.** La fusion n'attend pas ce travail (C-0033@766ebf10, ADR-0124@2dc00192), et cela reste vrai : le hook
   ne la refuse pas avant lui. Mais il ne l'autorise lui-même qu'une fois tous les contrôles réussis, celui-là compris, comme
   D-0385 le dit. Une session où Théo n'a rien écrit l'attend donc, pour ne pas s'arrêter sur un refus : de zéro à six
   minutes de plus, sur les trois dernières pull requests.

Le modèle de menace est dans B-0544, sa section de ce nom.

Écartés : ne lire que les contrôles exigés par la branche par défaut, moins que ce que Théo a validé ; un réglage qui nommerait des
contrôles à ne pas attendre, un garde-fou de plus à assouplir pour quelques minutes ; autoriser aussi l'outil du serveur GitHub, dont le
hook ne vérifie ni le dépôt ni la tête.

## Conséquences

Une fusion autorisée n'a plus que l'agent pour témoin de sa revue. Le hook lit GitHub pour cette commande, cinq secondes au plus, en
dernier. Un projet dont un travail est toujours sauté sur ses pull requests n'en profite pas : à reprendre s'il est vu. L'essai est la
fusion de la pull request du lot en session programmée ; refusée quand même, tout se retire. Se défait en retirant
`fusion_autorisee` du hook et `controles_reussis` de `engine/socle/state.py`, avec leurs tests ; dans un projet, en rendant la fusion à
l'humain dans la politique.
