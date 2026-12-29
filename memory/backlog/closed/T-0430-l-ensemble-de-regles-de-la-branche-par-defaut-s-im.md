<!-- socle: couche=backlog zone=publique -->
# T-0430 — L'ensemble de règles de la branche par défaut s'importe d'un fichier fourni, et l'installation ne demande plus que deux gestes

> statut : fait · origine : J-2026-12-29-G · besoin : B-0557 · lu : backlog@be10455c · ref : ce commit

La spécification de B-0557, en un commit : le fichier, posé ou donné par l'installeur, la dernière étape qu'il imprime, le guide et la référence dans les deux
langues, la page d'accueil si elle en parle, la note de version. Où vit le fichier se tranche ici, le nom de la CI pouvant être celui que le projet avait déjà.

## Fait quand

- [x] un test : le fichier exige la CI sous le nom qu'elle porte dans le projet, en français, en anglais, et sous un nom gardé
- [x] un test : l'état lit les règles du fichier comme une branche entièrement protégée
- [x] l'installeur et le guide ne demandent plus que l'import et la case, et le guide dit que la fusion automatique ne sert pas
