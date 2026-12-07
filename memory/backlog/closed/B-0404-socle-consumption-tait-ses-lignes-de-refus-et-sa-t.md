<!-- socle: couche=backlog zone=publique -->
# B-0404 — socle consumption tait ses lignes de refus et sa table des fenêtres closes quand elles sont vides : zéro ne se distingue pas de « pas regardé »

> statut : fait · origine : J-2026-11-29-AF · lu : backlog@4c9c2114 · réserve : hors critères du relevé d'après de chess du 29 novembre (D-0250) : une sortie à compléter, qui ne coûte aucun appel aux séances · trié : L-0064 · ref : ce commit

Hors critères dans le relevé d'après de chess du 29 novembre
(`docs/fabrication/chess/cout-et-frictions-2026-11-29.md`). Vérifié
dans `engine/socle/consumption.py` : la table « Fenêtres de cinq heures
closes par un refus » ne s'imprime que si une fenêtre l'a été, et les
lignes « refus PreToolUse » et « refus Stop » que si un refus a eu
lieu. Le relevé qui les lit ne sait pas si leur absence vaut zéro.

## Satisfait quand

- [x] chaque mesure que `socle consumption` rend se lit dans sa sortie, zéro compris
