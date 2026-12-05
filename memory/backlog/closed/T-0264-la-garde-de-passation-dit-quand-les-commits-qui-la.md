<!-- socle: couche=backlog zone=publique -->
# T-0264 — La garde de passation dit, quand les commits qui la rendent caduque descendent d'elle, que la session d'avant a continué sans la réécrire

> statut : fait · origine : J-2026-12-05-A · besoin : B-0412 · lu : backlog@c68c35ac · ref : ce commit

Le retour 1 de chess (J-2026-12-05-A) : la session qui avait écrit la
passation a commité ensuite sur sa branche sans la réécrire, et la garde
a dit « une autre session travaille sur le projet », faux. Quand les
commits trouvés descendent du commit de la passation, la garde le dit :
la session d'avant a continué après sa passation sans la réécrire.

## Fait quand

- [x] Un test de la garde sur des commits qui descendent de la passation
