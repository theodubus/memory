<!-- socle: couche=decisions zone=publique -->
# ADR-0166 — La fusion que la politique permet à l'agent est autorisée d'avance dans les réglages de Claude Code, par une règle étroite que pose l'installeur

> statut : acceptée · date : 2026-12-22 · source : B-0502@46a92f67, ADR-0126@5547db05, D-0347@1e1778f4, J-2026-12-22-AH@11a7186e, J-2026-12-22-AI@0efe229c · lu : decisions@5575697c

## Contexte

La politique permet à l'agent de fusionner sa pull request, et le hook laisse
passer la seule commande qui remplit ses conditions (ADR-0126@5547db05). Le
mode automatique de Claude Code a son propre juge, un classifieur, qui ne lit
pas la politique : il laisse passer la même fusion une fois et la bloque la
suivante. Théo l'a vu cinq fois (B-0502@46a92f67) ; une session programmée
attendrait alors sans lui.

L'essai (J-2026-12-22-AI) le mesure : sans règle, chaque fusion attend le
verdict du classifieur ; avec une règle d'autorisation étroite, il n'est pas
consulté. Le `gh` de l'essai était factice, la règle n'y a pas été jouée avec le
hook, et le blocage ne s'y est pas reproduit : sept fusions sur sept passaient
sans elle.

## Décision

1. Sous une politique qui permet la fusion, l'installeur ajoute à
   `permissions.allow`, dans `.claude/settings.json`, la règle
   `Bash(gh api -X PUT repos/<propriétaire>/<dépôt>/pulls/*/merge -f sha=*)`,
   à l'installation comme à la mise à jour. C'est la commande du guide, dans
   la forme que l'essai a vue marcher ; une autre écriture de la même fusion
   reste au classifieur.
2. Le dépôt est celui de l'origine, dans sa casse. Sans origine en ligne, rien
   n'est posé, et la règle en place reste.
3. Sous une politique qui ne permet pas la fusion, l'installeur retire la
   sienne, reconnue à sa forme. Il ne touche à aucune autre autorisation du
   projet.
4. L'outil `mcp__github__merge_pull_request` ne reçoit pas de règle : le hook
   n'y vérifie ni le dépôt ni la tête, et aucun blocage n'y a été vu.

Écarté : le hook qui répondrait « autorisé » pour la fusion qu'il vient de
juger. Il serait plus précis, mais le moteur se donnerait lui-même un droit ;
la règle se lit dans un fichier protégé, que l'humain approuve. À reprendre si
la règle ne suffit pas en session cloud.

## Conséquences

La règle passe par la demande de la mise à jour, comme tout changement des
réglages. Le modèle de menace est celui de B-0502@46a92f67 : seule la demande
de Claude Code se lève, le hook juge toujours la pull request.

Pas encore vu : Claude Code n'applique les autorisations d'un projet que dans
un dossier de confiance, et sa documentation ne dit pas ce qu'il en est d'une
session cloud. La première fusion d'un projet qui a la règle le dira ; B-0502
reste ouvert jusque-là.

Se défait en retirant `autoriser_la_fusion` de l'installeur ; dans un projet,
en rendant la fusion à l'humain dans la politique, puis en relançant
l'installeur.
