<!-- socle: couche=backlog zone=publique -->
# T-0332 — La part calculée dit ce qui reste ouvert, et compte dans la réserve les besoins passés par elle pendant la fenêtre

> statut : fait · origine : J-2026-12-21-X · besoin : B-0482 · lu : backlog@c7cb5ce7 · ref : J-2026-12-21-Z

Un commit, sans changer de valeur attendue. Sous la ligne « entrées
ouvertes », qui compte ce qui s'est ouvert pendant la fenêtre, une ligne
dit combien en restent ouvertes aujourd'hui. La réserve compte aussi les
besoins qui y sont passés pendant la fenêtre : ceux dont un fichier du
backlog a porté le champ `réserve` dans un commit de la fenêtre, lus par
un seul `git log`, sans recharger la mémoire de chaque commit. Un besoin
passé par la réserve sans ce champ, à placer, reste invisible : la
limite se dit dans le code. Les tests, la note de version en français et
en anglais, les messages traduits.

## Fait quand

- [x] Un test lit sous « entrées ouvertes » la ligne de celles qui restent ouvertes
- [x] Un test, sur un dépôt git, sort de la réserve un besoin qui y est entré puis l'a quittée pendant la fenêtre, à la première revue comme aux suivantes
