<!-- socle: couche=backlog zone=publique -->
# T-0288 — La règle du prompt de mise à jour d'un pilote, dans delegate-lot : rien n'y suppose la copie en place

> statut : fait · origine : J-2026-12-08-E · besoin : B-0435 · lu : backlog@3158898b · ref : ce commit

Un commit : `.claude/skills/delegate-lot/SKILL.md` dit que le prompt de
mise à jour d'un pilote ne suppose pas la copie en place, et que chacun
de ses points ne vaut que si l'installeur imprime l'une de ses notes ;
les prompts de chess et de turtle_survival
(`docs/fabrication/chess/prompt-mise-a-jour.md`,
`docs/fabrication/turtle_survival/prompt-mise-a-jour.md`) suivent la
règle.

## Fait quand

- [x] La règle est dans `delegate-lot`, et les prompts de mise à jour la suivent : chacun de ses points nomme les notes qui le déclenchent
