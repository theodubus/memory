<!-- socle: couche=backlog zone=publique -->
# T-0269 — La fin de tour avertit quand un commit poussé sur une branche où une passation attend ne la réécrit pas

> statut : fait · origine : J-2026-12-06-D · besoin : B-0412 · lu : backlog@cbb9505e · ref : D-0268@133c8742, ce commit

Sur la décision de Théo (D-0268, option (a)) : la fin de tour avertit,
sans rien refuser, quand la branche distante porte une passation en
attente et qu'un commit poussé après elle ne la réécrit pas, celle que
la garde de la session suivante refuserait (T-0264 en dit déjà la
raison à la reprise). L'avertissement dit la voie : réécrire la
passation (`socle handoff write`) dans un commit poussé, puis relancer
la garde. Le hook avant push ne change pas. Avec sa note de version,
française et anglaise.

## Fait quand

- [x] Un test : une passation poussée, puis un commit poussé qui ne la réécrit pas, font avertir la fin de tour ; la passation réécrite dans ce commit ne la fait pas avertir
