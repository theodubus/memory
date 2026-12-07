<!-- socle: couche=backlog zone=publique -->
# B-0428 — En mode amont, un test qui ne perd que des phrases de la section du socle d'AGENTS.md, du guide ou des étapes de reprise de la garde passe tests.attendus sans validation, comme un gabarit de skill

> statut : ouvert · origine : J-2026-12-07-U · lu : backlog@0778d979

La suggestion 1 de la revue de cap 16, retenue par Théo (D-0279,
J-2026-12-07-Q). Depuis B-0353 (ADR-0110), en mode amont, un test qui ne
perd que des phrases d'un gabarit de skill passe `tests.attendus` sans
validation, la revue du lot les jugeant
(`engine/socle/checks_tests.py`, `juge_des_skills`). Le reste du texte
que l'agent lit en exige une : la section du socle du gabarit
d'`AGENTS.md` et le guide (`HELP.md`), qu'ADR-0110 dit de même nature
qu'un skill, et les étapes de reprise que la garde imprime
(`engine/socle/handoff.py`), où ADR-0131 a mis la procédure du skill
`socle-handoff`. Dans la fenêtre de la revue, cinq des neuf réponses de
Théo étaient de ces autorisations (D-0266, D-0267, D-0269, D-0274,
D-0277). La validation reste due pour les verdicts d'un contrôle, les
formats que Théo a validés, et en mode projet.

À trancher dans sa spécification : comment les étapes de la garde, des
phrases d'un module Python, se reconnaissent (un gabarit texte hors du
code, auquel le mécanisme d'ADR-0110 s'applique tel quel, ou une liste
de leurs phrases) ; une validation couvrant tout test qui affirme
l'ancienne forme du changement validé, l'option de la suggestion.
Un garde-fou s'assouplit : son modèle de menace s'écrit avant sa tâche,
puis une demande validée (politique, point 1).

## Satisfait quand

- [ ] En mode amont, un test qui ne perd que des phrases de la section du socle du gabarit d'`AGENTS.md`, du guide ou des étapes de la garde passe `tests.attendus` sans validation
- [ ] Un test qui perd une phrase d'un verdict de contrôle, ou d'un format que Théo a validé, reste refusé sans validation
