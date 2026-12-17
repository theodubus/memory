<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0086 est clos (J-2026-12-16-AF) ; sa pull request, CI verte, attend
que Théo la fusionne (J-2026-12-17-B). L-0087 (T-0314) n'est pas
démarré : la semaine est à 89 %, remise à zéro le 21 décembre à 2 h UTC.
Sa première étape est faite : le hook avant outil rend bien son
`additionalContext` à l'agent (J-2026-12-17-A, F-0028), la
spécification de B-0464 tient.

## Prochaines étapes

1. La pull request de L-0086 fusionnée par Théo ; puis la distribution
   vérifiée, `prune-branches`, la pull request de cette branche ouverte.
2. Après la remise à zéro de la semaine, L-0087 (T-0314) : le code selon
   la spécification de B-0464 et son ADR, l'auto-test, la note de
   version, la revue adversariale ; la demande à Théo qui nomme chaque
   test dont la valeur attendue change.
3. Au prochain tour de retours des pilotes, la question de
   C-0035@3e1f2526 à Théo ; puis B-0101, JA-0003 (B-0391), B-0104,
   B-0158, B-0188, B-0369.
