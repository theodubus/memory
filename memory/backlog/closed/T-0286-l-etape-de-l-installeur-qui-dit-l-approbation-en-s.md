<!-- socle: couche=backlog zone=publique -->
# T-0286 — L'étape de l'installeur qui dit l'approbation en session cloud nomme --protected et sépare ses trois cas en sous-points

> statut : fait · origine : J-2026-12-08-E · besoin : B-0434 · lu : backlog@3158898b · ref : ce commit

Un commit : l'étape de « Et maintenant » (`et_maintenant`,
`engine/socle/installer.py`) qui dit comment approuver les fichiers
protégés en session cloud nomme `socle new request "<décision>"
--protected`, puis dit ses trois cas chacun sur son sous-point : la
branche par défaut qui exige la CI du socle, celle qui ne l'exige pas, la
session qui a dû ajouter le dépôt du socle. Les phrases que les tests
existants lisent restent, chacune dans un sous-point.

## Fait quand

- [x] Un test : l'étape nomme `--protected`, et chacun des trois cas est sur son propre sous-point, en français et en anglais
- [x] Les tests existants de cette étape passent sans valeur attendue changée
