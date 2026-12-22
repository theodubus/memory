<!-- socle: couche=decisions zone=publique -->
# ADR-0164 — Le socle se publie par versions numérotées, dont le numéro dit si la mise à jour vaut la peine, et l'état d'un projet en retard le fait dire à l'humain

> statut : acceptée · date : 2026-12-22 · source : B-0500@935f23cd, D-0350@3cb46ccd, ADR-0040@0f8b7bb0, ADR-0077@1b7b9292, ADR-0078@a50bf2ef · lu : decisions@9c210493

## Contexte

Le moteur se dit 0.2.0 depuis le 9 novembre, et chaque fusion se publie :
vingt-cinq fois du 15 au 22 décembre (J-2026-12-22-AC@e323da33). Théo compte équiper
d'autres projets et veut s'y retrouver ; il valide de vrais numéros, qui
disent si la mise à jour vaut la peine, des versions à la place de chaque
fusion, et que chaque projet en retard le dise (D-0350).

## Décision

1. **Le numéro dit s'il faut mettre à jour.** `X.Y.Z`, dans
   `engine/socle/__init__.py` : `Z` monte pour des corrections qui ne
   demandent rien, `Y` quand la version vaut la peine ou qu'une de ses notes
   demande un geste. Un test refuse une version de corrections dont une note
   demande un geste ; que la version vaille la peine, l'agent en juge.
2. **Les notes sous leur version**, par un titre de niveau 1 (`# 0.3.0 —
   2026-12-22`, `# À venir` pour la prochaine) : l'identifiant d'une note
   (ADR-0078@a50bf2ef) reste ce que l'installeur compare, et ne change pas.
3. **Un numéro nouveau se publie, rien d'autre.** `distribution.yml` cherche
   l'étiquette `v<numéro>` dans le dépôt public : présente, il ne pousse
   rien ; absente, il pousse le moteur et l'étiquette ensemble. C'est ce qui
   change d'ADR-0040@0f8b7bb0 : le reste en tient.
4. **L'état d'un projet lit ces étiquettes** par un `git ls-remote`, sans
   clone, à chaque calcul de l'état. `X` ou `Y` monté : une ligne parmi ce
   qui demande d'agir, à dire à l'humain sous « Ensuite » — jamais sous
   « Pour toi », une mise à jour pouvant s'ignorer. `Z` seul : une ligne
   parmi ce qui informe. Un échec, un délai de cinq secondes dépassé : rien.
   Aucune requête en mode amont, ni pour un projet dont l'origine n'est pas
   en ligne.
5. **La garantie se vérifie** : la CI rejoue la mise à jour depuis la
   première version numérotée et depuis la dernière publiée, dont le commit
   se lit dans l'historique. Celles d'entre les deux ne se rejouent pas.

Écartés : une étiquette posée à la main ou une release GitHub, un geste de
plus pour la même information ; un résultat gardé une journée, qu'une
session cloud, neuve à chaque fois, ne trouverait pas ; un réglage pour
taire la ligne, que personne n'a demandé.

## Conséquences

Une correction fusionnée n'atteint un projet que dans une version : une
urgence se publie en montant `Z`. L'agent de l'atelier décide quand publier,
à la clôture d'un lot. Chaque démarrage d'un projet fait une requête à
GitHub de plus. Un projet resté en 0.2.0 ne sait rien des versions avant sa
première mise à jour. Ce qui reste supposé : qu'une session cloud d'un
projet lise les étiquettes du dépôt public comme elle le clone déjà ; la
première version qui suivra la 0.3.0 le montrera. Se défait en retirant
le module `versions` du moteur et ses deux appels, et la recherche de
l'étiquette du workflow.
