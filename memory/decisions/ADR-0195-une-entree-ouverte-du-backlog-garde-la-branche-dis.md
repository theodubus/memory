<!-- socle: couche=decisions zone=publique -->
# ADR-0195 — Une entrée ouverte du backlog garde la branche distante qu'elle nomme : l'état la dit à part, l'humain ne la voit plus, l'agent ne la supprime pas

> statut : acceptée · date : 2026-12-24 · source : B-0538@09d8090e, ADR-0114@679f6e04, ADR-0188@e2593bb0 · lu : decisions@4d7379f0

## Contexte

L'état donne à l'humain toute branche distante sans activité depuis sept jours, « à livrer ou à supprimer ». Seule la politique
(`[human] keep_branches`) en taisait une, et l'agent n'écrit pas ce fichier. Chez chess, une branche que l'agent gardait, et dont le
backlog disait pourquoi, était redemandée à Théo à chaque démarrage (B-0538@09d8090e).

## Décision

1. **L'entrée qui dit pourquoi une branche se garde la nomme** : `branche : <nom>`, sur sa ligne de métadonnées, à toute forme
   d'entrée du backlog, plusieurs séparées par des virgules. Un nom exact, jamais un motif : une entrée ne tait que ce qu'elle nomme.
2. **Tant qu'elle est ouverte, la branche ne revient à personne** : ni à l'humain, au démarrage comme en fin de tour, ni à
   `socle prune-branches` (ADR-0114@679f6e04), même contenue ailleurs.
3. **Elle ne disparaît pas** : l'état la dit sur une ligne à part, avec son entrée, comme une action qui attend
   (ADR-0188@e2593bb0).
4. **L'entrée close, la branche se juge comme les autres.** Rien d'autre à tenir à jour.
5. **Une branche inactive donnée à l'humain dit comment la garder** : l'agent l'apprend là où il en a besoin.
6. Une branche gardée que l'origine n'a plus, et dont la référence locale garde seule un commit que la mémoire cite, se dit
   toujours à étiqueter : la garder ne la sauve plus.

Écartés : une liste de branches gardées, dans la mémoire ou les garde-fous, un registre que rien ne vide ; que l'agent écrive
`keep_branches`, la politique restant à l'humain.

## Conséquences

Une entrée jamais close garde sa branche sans fin : l'état la montre à chaque démarrage. Un nom mal écrit ne garde rien, et la
branche revient. `keep_branches` reste pour ce que l'humain garde, par motif. Se défait en retirant `branches_gardees` de
`engine/socle/memory.py` et ses deux appels.
