<!-- socle: couche=backlog zone=publique -->
# B-0552 — Une session finie du projet reste ouverte dès que dix sessions du compte, tous projets mêlés, l'ont suivie : la reprise ne la voit plus jamais

> statut : fait · origine : J-2026-12-28-H · ref : T-0297, ADR-0158, ADR-0159, C-0036@1dd1e2aa, ce commit · lu : backlog@25944719

Relevé par Théo le 28 décembre : deux sessions de suite ont repris le travail sans archiver celle du 25 décembre (L-0129), finie et encore ouverte.

Fondé, lu dans l'étape `renommer` (`engine/socle/templates/handoff-steps.md`) et dans `archivage_sans_passation` (`engine/socle/handoff.py`) : toutes deux
listent les sessions du compte avec `limit` 10. T-0297 l'avait ramené de 100 à 10 pour ce que coûte la lecture. Dix sessions tous projets
mêlés passent en un jour ou deux : une session que la chaîne n'atteint pas en sort, et ne revient plus dans la liste. Une gêne que
l'humain nomme : elle ne va pas en réserve.

## Satisfait quand

- [x] une session finie du projet est archivée par la reprise suivante, quel que soit le nombre de sessions des autres projets passées depuis
