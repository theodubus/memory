<!-- socle: couche=backlog zone=publique -->
# T-0349 — Le skill socle-handoff dit la demande ponctuelle dans les deux sens, sans toucher au mode par défaut

> statut : fait · origine : D-0349@b61244fe · besoin : B-0499 · lu : backlog@d8d2f062 · ref : ce commit

Le gabarit du skill `socle-handoff`, français et anglais, sa copie reposée
par l'installeur en mode amont, la note de version dans les deux langues, et
le guide s'il dit les modes. Le skill est à un octet de sa limite : le texte
nouveau en remplace un autre. À peser au passage : la garde donne les heures
des réveils du compte qui a écrit la passation, fausses pour une reprise à la
main sur un autre.

## Fait quand

- [x] un test lit dans les deux langues la demande ponctuelle, ses deux sens, et que le mode par défaut ne change pas
- [x] un test : une passation écrite avec une heure à venir est acceptée à une reprise à la main
- [x] le skill tient sous sa limite, sa copie identique à son gabarit
