<!-- socle: couche=backlog zone=publique -->
# T-0387 — La session qui a écrit la passation acceptée s'archive sans regarder unpushed_work : son dernier commit poussé est la passation

> statut : fait · origine : J-2026-12-23-AT · besoin : B-0522 · lu : backlog@02573b67 · ref : ce commit

Dans les étapes `chaine` et `chaine-d-avant` de `engine/socle/templates/handoff-steps.md`, et leur version anglaise :
`unpushed_work` ne retient plus la session qui a écrit la passation acceptée. Il compte toujours pour les autres
sessions de la remontée et du balayage. Une attente ne la retient pas non plus : ni un `status_bucket` à `working`, ni un réveil qui la vise. La session qui
reprend prend l'attente à son compte, retire les tâches programmées de l'autre, puis l'archive. Seul un tour qui écrit
ou pousse encore la retient, le temps qu'il finisse : elle le relit à la fin de son premier tour, sans rendre la main à
l'humain pour cela. À vérifier avant d'écrire l'étape : ce qui distingue ce tour d'une simple attente (`get_session`,
`list_events`). Le skill `socle-handoff` fait supprimer les branches locales de brouillon avant
d'écrire la passation, pas après. Note de version, française et anglaise.

## Fait quand

- [x] Un test : les deux étapes, en français et en anglais, archivent la session qui a écrit la passation même si `unpushed_work` est vrai, et le gardent comme condition pour les autres
- [x] Un test : les deux étapes, dans les deux langues, disent quoi faire d'une session qui a passé la main et attend encore un travail
- [x] Le skill `socle-handoff` range les branches locales avant la passation, dans les deux langues
