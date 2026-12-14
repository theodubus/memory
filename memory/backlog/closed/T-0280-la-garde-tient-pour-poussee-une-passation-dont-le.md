<!-- socle: couche=backlog zone=publique -->
# T-0280 — La garde tient pour poussée une passation dont le commit est sur une branche de l'origine

> statut : fait · origine : J-2026-12-14-A · besoin : B-0437 · lu : backlog@929a2f7e · ref : ce commit

Dans `_locale` (`engine/socle/handoff.py`), la passation du clone est poussée si son estampille est connue de l'origine, ou si le commit qui l'a écrite dans HEAD (`_ecrite_par`) est sur une branche de l'origine ; sinon, refusée comme avant. La vérification des commits d'après reste.

## Fait quand

- [x] Un test joue un clone resté sur un commit ancien de sa branche, dont la passation a été réécrite puis poussée : la garde ne dit plus « pas poussée » et juge la passation la plus récente de l'origine
- [x] Le test d'une passation commitée qu'aucune branche de l'origine ne porte, et le défaut injecté « passation non poussée » de l'auto-test, refusent comme avant
