<!-- socle: couche=backlog zone=publique -->
# T-0387 — La session qui a écrit la passation acceptée s'archive sans regarder unpushed_work : son dernier commit poussé est la passation

> statut : ouvert · origine : J-2026-12-23-AT · besoin : B-0522 · lu : backlog@02573b67

Dans les étapes `chaine` et `chaine-d-avant` de `engine/socle/templates/handoff-steps.md`, et leur version anglaise :
`unpushed_work` ne retient plus la session qui a écrit la passation acceptée. Il compte toujours pour les autres
sessions de la remontée et du balayage. Le skill `socle-handoff` fait supprimer les branches locales de brouillon avant
d'écrire la passation, pas après. Note de version, française et anglaise.

## Fait quand

- [ ] Un test : les deux étapes, en français et en anglais, archivent la session qui a écrit la passation même si `unpushed_work` est vrai, et le gardent comme condition pour les autres
- [ ] Le skill `socle-handoff` range les branches locales avant la passation, dans les deux langues
