<!-- socle: couche=backlog zone=publique -->
# T-0323 — Le récap qui donne à l'humain un fichier à modifier sur GitHub le donne avec le lien de sa page de modification

> statut : fait · origine : J-2026-12-20-U · besoin : B-0476 · ref : C-0043@a4dcc23b, T-0321, ce commit · lu : backlog@bc8578eb

Un commit, avec T-0321, qui touche la même règle : le lot choisit, par
une ADR, entre la règle des liens de la section du socle d'`AGENTS.md`
(« Un fichier à lire, ou une pull request, se donne par son lien »),
étendue au fichier à modifier et à la branche à supprimer, et le
contrôle des liens de la fin de tour, qui avertirait d'une action pour
l'humain donnée sans lien. Si `socle url` gagne la page de modification
(`--edit`), le récap la recopie. Une note de version.

## Fait quand

- [x] Un test : un projet installé dit à son agent, ou le contrôle de la fin de tour lui rappelle, de donner un fichier à modifier sur GitHub avec le lien de sa page de modification
