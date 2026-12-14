<!-- socle: couche=backlog zone=publique -->
# L-0077 — Lot — les retours du 14 décembre, premier : la garde de passation, le push de mémoire seule, les branches et les liens

> statut : fait · origine : J-2026-12-14-A · lu : backlog@929a2f7e · après : T-0280, T-0281, T-0282, T-0283, T-0284 · utilisation-début : 19 % @ 2026-12-14T14:30:00Z, 2 % @ 2026-12-21T02:00:00Z · ref : ce commit · utilisation-fin : 80 % @ 2026-12-14T14:30:00Z, 11 % @ 2026-12-21T02:00:00Z

Le premier lot des retours du 14 décembre (J-2026-12-14-A), dans
JA-0006 : ce qui arrête ou ralentit le travail d'un projet, et ce qui
encombre ce que l'humain lit. La garde qui refuse à tort la reprise d'une
chaîne programmée (T-0280, `engine/socle/handoff.py`) ; les étapes de
l'adaptateur au push d'une plage de mémoire seule (T-0281,
`engine/socle/hooks.py`) ; la branche refusée comptée deux fois et la
branche dont le contenu est déjà dans la branche par défaut (T-0282,
T-0283, `engine/socle/human.py`, `engine/socle/branches.py`, la section
du socle d'`AGENTS.md`) ; le lien suivi d'un paramètre (T-0284,
`engine/socle/checks_memory.py`). Il change un garde-fou, la garde de
passation et le hook avant push : revue adversariale. Les autres
besoins du tri (B-0434, B-0435, B-0438, B-0439, B-0441 à B-0444) vont aux
lots suivants : l'installeur, puis la fin de tour et les sessions
cloud ; une seule mise à jour des pilotes après eux.

## Revues

### Passe 1 — 2026-12-14

Commits : 14a935bf..123f486b

- Bloquant : une branche neuve jugée depuis la base comptait le code de la branche de la session d'avant, le cas mesuré qui motive B-0433
- Bloquant : un `git diff` en échec faisait donner à supprimer une branche qui porte un travail unique
- Ouvre : rien
