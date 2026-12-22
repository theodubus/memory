# Essai du socle sur chess

Les fichiers de ce répertoire préparent l'installation du socle sur
`theodubus/chess` (jalon 8). Rien n'y a été poussé : les essais tournent sur
un clone jetable.

- `docs/fabrication/chess/adaptateur.toml` — l'adaptateur proposé : l'adaptateur Rust
  maintenu, plus les étapes propres à chess reprises de sa CI et de son
  script de vérification. À valider par Théo à l'installation.
- `docs/fabrication/chess/mutation-caps.toml` — les plafonds de mutation de chess, repris
  tels quels avec le renvoi à leur raison écrite.

- `docs/fabrication/chess/essai-a-blanc-2026-11-11.md` — le compte rendu de l'essai à blanc du
  11 novembre 2026, avec la version publiée du socle.
- `docs/fabrication/chess/installation-2026-11-11.md` — le compte rendu de l'arrêt de
  l'installation réelle à son étape 3, sur une condition fausse du prompt.
- `docs/fabrication/chess/installation-2026-11-12.md` — le compte rendu de l'installation
  faite, et les neuf constats qu'elle a rendus côté socle.
- `docs/fabrication/chess/mise-a-jour-2026-11-13.md` — le compte rendu de la mise à
  jour faite, et les huit gênes qu'elle a rendues côté socle.
- `docs/fabrication/chess/mise-a-jour-2026-11-26.md` — le retour de la deuxième mise
  à jour, ses sept gênes et leur tri.
- `docs/fabrication/chess/usage-2026-11-26.md` — le retour d'usage du socle sur chess
  après cette mise à jour, ses trois gênes et leur tri.
- `docs/fabrication/chess/cout-et-frictions-2026-11-26.md` — le troisième retour
  d'usage, du 12 au 26 novembre : le coût du socle compté en appels, les
  refus des hooks classés, et des propositions (B-0367).
- `docs/fabrication/chess/cout-et-frictions-2026-11-28.md` — le relevé d'après, sur
  une séance ordinaire après la mise à jour du 28 novembre, ses neuf
  constats et leur tri (B-0383).
- `docs/fabrication/chess/mise-a-jour-2026-11-28.md` — le retour de la troisième mise
  à jour, ses six gênes et leur tri.
- `docs/fabrication/chess/mise-a-jour-2026-11-29.md` — le compte rendu de la
  quatrième mise à jour, ses cinq gênes et leur tri : aucune remise à jour
  (B-0400).
- `docs/fabrication/chess/cout-et-frictions-2026-11-29.md` — le relevé d'après de la
  quatrième mise à jour, jugé sur les cinq critères de JA-0006, et le tri
  de ses constats (B-0401 à B-0405).
- `docs/fabrication/chess/retours-2026-12-16.md` et
  `docs/fabrication/chess/retours-2026-12-19.md` — les constats de chess
  collés par Théo après la mise à jour du 15 décembre, à trier.
- `docs/fabrication/chess/mise-a-jour-2026-12-21.md` — le compte rendu de
  la mise à jour du 21 décembre, la première par le skill `socle-update`
  seul, et son tri.
- `docs/fabrication/chess/mise-a-jour-2026-12-22.md` — le compte rendu de
  la mise à jour du 22 décembre, et son tri (B-0492).
- `docs/fabrication/chess/prompt-mise-a-jour.md` — le prompt des mises à
  jour jusqu'au 15 décembre. Sans objet depuis le 21 décembre (D-0337) :
  un pilote se met à jour par « mets à jour le socle » dans une de ses
  sessions, que mène le skill `socle-update`.
- `docs/fabrication/chess/prompt-installation.md` — les deux prompts de l'installation, à
  coller dans la session de chess : installer, puis poser la feuille de route.

## Ce que les essais ont montré

Porte du jalon 2 (`J-2026-10-10-F`) : en mode adoption, l'audit tourne sur
chess entier en trois secondes et passe, quatre contrôles en avertissement.

Porte du jalon 3 (`J-2026-10-10-H`) : avec cet adaptateur, `socle verify`
exécute les étapes de la CI de chess et elles passent toutes, en quatre
minutes et demie dans le conteneur.

Ce que l'installation sur chess demandera : renommer `CLAUDE.md` en
`AGENTS.md` est une décision, puisque 35 fichiers de chess le nomment ; la
reprise des plafonds de mutation ; une raison écrite sur le test de
déterminisme de la recherche.
