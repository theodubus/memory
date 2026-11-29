<!-- socle: couche=backlog zone=publique -->
# T-0240 — La fin de tour juge les lignes qui suivent la ligne de titre de la feuille de route, et socle-batch donne roadmap --format markdown et sa sortie entière

> statut : fait · origine : J-2026-11-29-T · besoin : B-0397 · lu : backlog@dfc70941 · ref : ce commit

Le contrôle de la feuille de route à la fin du tour et le gabarit du
skill `socle-batch`, en français et en anglais, dans le lot de la mise à
jour de chess, avant son prompt ; la note de version, française et
anglaise ; la copie protégée du skill remise par l'installeur en mode
amont.

## Fait quand

- [x] un message qui porte la ligne de titre de la feuille de route suivie d'un résumé est refusé à la fin du tour : son défaut injecté dans l'auto-test, et la sortie entière pour témoin sain
- [x] le gabarit de `socle-batch`, en français et en anglais, nomme `socle roadmap --format markdown` et sa sortie entière, et un test le lit
- [x] la note de version le dit, en français et en anglais
