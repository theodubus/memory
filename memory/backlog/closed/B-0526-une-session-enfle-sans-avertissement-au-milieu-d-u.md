<!-- socle: couche=backlog zone=publique -->
# B-0526 — Une session enfle sans avertissement au milieu d'un long tour : l'alerte n'arrive qu'à la fin de tour

> statut : fait · origine : J-2026-12-24-D · lu : backlog@ffac9497 · ref : J-2026-12-24-O

Vu chez turtle_survival le 24 décembre (`docs/fabrication/turtle_survival/mise-a-jour-2026-12-24.md`, gêne 2) : de 85 000 à 700 000 jetons en un lot, environ 90 images regardées dans la
conversation. L'alerte d'ADR-0140@ef24a788 est à la fin du tour, et un lot mené sans l'humain tient en un seul tour : elle arrive
quand il n'y a plus rien à épargner. Chaque appel y relit tout le contexte, que le socle laisse monter jusqu'à un million de
jetons (ADR-0156@74d0ff90).

## Spécification

1. Le hook avant commit, sous Claude Code, lit la transcription de la session et dit la taille du contexte une fois passé le
   seuil d'ADR-0140 : en une ligne, sans jamais refuser. Un lot commite à chaque tâche, c'est là que l'agent peut encore choisir.
2. La ligne dit quoi faire : confier la suite à un sous-agent, ou ranger et passer la main après la tâche en cours.
3. Une transcription absente ou illisible ne dit rien, et ne ralentit pas le commit.
4. `socle-batch` nomme, parmi les tâches qu'un sous-agent mène, celle qui regarde beaucoup d'images : chacune reste dans le
   contexte et se relit à chaque appel.

Écarté : que `socle start` demande qui fait chaque tâche, une question de plus à chaque lot pour un cas rare.

## Satisfait quand

- [x] Dans un lot mené d'un seul tour, l'agent apprend que sa session coûte trop avant la fin du lot
- [x] Le skill dit de confier à un sous-agent une tâche qui regarde beaucoup d'images
