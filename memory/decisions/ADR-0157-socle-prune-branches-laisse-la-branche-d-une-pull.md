<!-- socle: couche=decisions zone=publique -->
# ADR-0157 — `socle prune-branches` laisse la branche d'une pull request pas encore fusionnée, que l'origine montre par ses références refs/pull

> statut : acceptée · date : 2026-12-22 · source : B-0491@0e6cf24b, T-0342@7f49b802, ADR-0114@679f6e04, ADR-0149@8999e433 · lu : decisions@7a007a2c

## Contexte

ADR-0114@679f6e04 acceptait qu'une pull request ouverte depuis une
branche que la commande supprime se ferme avec elle, son contenu gardé
ailleurs. Depuis ADR-0149@8999e433, la session qui reprend sur la branche
d'une autre laisse ouverte la pull request de celle-ci jusqu'à la fusion
de la sienne, pour que GitHub la tienne alors pour fusionnée. Dès le
premier push, la branche de l'autre est contenue dans la sienne : l'état
demande de la supprimer, contre l'étape de la reprise qui dit d'attendre.
turtle_survival l'a relevé en usage réel (B-0491).

Le moteur ne parle qu'à git : l'outil GitHub d'une session n'est pas le
sien. Trois voies : prévenir dans le texte de l'état, comme il le fait
pour l'humain ; ne supprimer que ce que la branche par défaut contient ;
ou lire les pull requests par git, que GitHub montre sous
`refs/pull/<n>/head`, sans dire si elles sont ouvertes.

## Décision

La troisième. Une branche que la branche par défaut ne contient pas, et
dont la tête est celle d'une pull request de l'origine (`git ls-remote
origin 'refs/pull/*/head'`), porte une pull request pas encore fusionnée :
`socle prune-branches` la laisse, en nommant la pull request, et l'état ne
la donne ni à l'agent ni à l'humain. Sauf si le contenu de la branche est
déjà, identique, dans la branche par défaut : une fusion par squash, dont
la pull request est fusionnée sans que ses commits y soient. La question
ne se pose à l'origine que s'il y a une telle branche à juger. Sans réponse de l'origine, la
commande laisse la branche ; l'état la donne comme avant, avec sa note sur
la liste non confirmée.

Une branche que la branche par défaut contient se supprime comme avant :
sa pull request est fusionnée. Le reste d'ADR-0114 tient.

Écartées : le texte seul, qui laisse à l'agent un arbitrage à chaque
reprise ; la branche par défaut seule, qui garderait aussi la branche
d'une passation sans pull request, que B-0145@7b373288 voulait supprimer.

## Conséquences

La branche d'une session d'avant part après la fusion, plus avant. Une
pull request fermée sans fusion garde aussi sa branche, jusqu'à ce que son
contenu entre dans la branche par défaut : git ne la distingue pas d'une
ouverte. Une origine hors de GitHub, sans `refs/pull/`, garde le
comportement d'avant. Se défait en retirant la question et ses deux
appels.
