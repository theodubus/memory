<!-- socle: couche=backlog zone=publique -->
# T-0397 — Remettre la copie du workflow de la CI de l'atelier à son gabarit, et python-versions.yml avec elle, une fois la demande validée

> statut : ouvert · origine : J-2026-12-24-M · après : D-0377 · besoin : B-0524 · lu : backlog@b61c498f

`.github/workflows/socle.yml` est protégé : ce dépôt ne suit le gabarit de T-0391 qu'une fois la demande validée, à
l'empreinte qu'elle cite. L'installeur relancé en mode amont (`install --target . --mode amont`) pose la copie.
`.github/workflows/python-versions.yml`, que rien ne protège, prend les mêmes déclencheurs dans le même commit : un test exige
qu'ils soient ceux de `socle.yml`. Si le gabarit a changé depuis, l'empreinte aussi : une demande nouvelle.

## Fait quand

- [ ] L'état ne dit plus la copie en retard sur son gabarit
- [ ] Vu ici, sur une pull request : un push, une seule exécution de « Socle » et de « Versions de Python »
