<!-- socle: couche=backlog zone=publique -->
# B-0410 — Un projet équipé n'a pas de voie pour remplacer un adaptateur qu'il a adapté, en session cloud

> statut : fait · origine : J-2026-11-30-K · lu : backlog@b92ae05c · ref : D-0261, ce commit · priorité : haute

Relevé dans turtle_survival, que Théo fait corriger pendant la pause
(D-0261). Relancé sur un projet équipé avec `--adapter <fichier.toml>`,
l'installeur garde `.socle/adapter.toml`, que le projet a adapté, et dit
de « proposer le changement à l'humain par une demande ». La section
« Démarrer » du guide (`engine/socle/HELP.md`) dit pourtant que ce qui
ne va pas se corrige en relançant l'installeur avec les bonnes options,
un adaptateur propre au projet se donnant par `--adapter`. En session
cloud, l'humain n'a pas de terminal pour `socle approve`, et l'agent
n'écrit jamais un fichier protégé : la seule voie trouvée a été que
l'humain supprime l'adaptateur sur GitHub, puis que l'agent relance
l'installeur, la CI rouge entre les deux.

Attendu par Théo : une voie documentée et gardée, par exemple
l'installeur qui remplace l'adaptateur principal quand une demande
validée cite l'empreinte du fichier donné par `--adapter` ; à défaut,
le guide et le message de l'installeur accordés avec ce qu'il fait.
Un garde-fou change : la spécification porte son modèle de menace.

## Satisfait quand

- [x] En session cloud, un projet équipé remplace son adaptateur adapté par un autre, donné par `--adapter`, sur une décision de l'humain, sans écriture d'un fichier protégé par l'agent ni CI rouge entre deux gestes
- [x] Le guide et le message de l'installeur disent cette voie, et ce que l'installeur fait sans elle
