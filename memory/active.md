<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

La mise à jour de chess d'un coup (C-0024@68f54ebf) est faite le
29 novembre : chess a le moteur de `main`, et sa pull request 329 attend
sa CI et la fusion de Théo. Son compte rendu, versé et trié
(`docs/fabrication/chess/mise-a-jour-2026-11-29.md`, J-2026-11-29-AD),
ouvre B-0400 dans JA-0006 ; ses quatre autres gênes étaient des fautes
du prompt, corrigées. Le socle se met en pause dans l'état satisfaisant
de C-0031@d3a29a9d, que jugera le relevé d'après de chess. Mode : le
prompt à copier (D-0173).

## Prochaines étapes

1. B-0400 : le découper en tâche et le mener en lot. Ce lot change
   `engine/` : `MOTEUR_DE_CHESS` y avance à `e0f31788`, le moteur que
   chess a reçu (B-0368).
2. Le relevé d'après de chess, quand Théo l'apporte : le verser, juger
   ses cinq critères, puis B-0394 ; si l'état est satisfaisant, JA-0006
   se clôt et le socle se met en pause.
3. Après JA-0006 : B-0101, JA-0003 (B-0391), B-0104, B-0158, B-0188,
   B-0369.
