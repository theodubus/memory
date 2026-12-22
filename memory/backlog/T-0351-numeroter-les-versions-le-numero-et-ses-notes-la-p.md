<!-- socle: couche=backlog zone=publique -->
# T-0351 — Numéroter les versions : le numéro et ses notes, la publication d'une version à la place de chaque fusion

> statut : ouvert · origine : J-2026-12-22-AD · besoin : B-0500 · lu : backlog@5378f552

Les points 1 à 3 de la spécification de B-0500 : le moteur passe en 0.3.0,
ses notes se rangent par version, `distribution.yml` ne publie qu'un numéro
nouveau, avec son étiquette. La lecture des notes par l'installeur
(`entrees_des_notes`) s'arrête à un titre de version. Le README, le guide,
`docs/fabrication/architecture.md` et `AGENTS.md` le disent ; le skill
`delegate-lot` dit comment se publie une version.

## Fait quand

- [ ] Un test : les titres de version sont les mêmes dans les deux langues, décroissants, chacun avec au moins une note, et le plus récent est celui du moteur
- [ ] Un test : une version dont seul le dernier chiffre monte n'a aucune note qui demande un geste
- [ ] Un test joue l'étape du workflow contre un dépôt nu : un numéro déjà publié ne pousse rien, un numéro nouveau pousse le moteur et son étiquette
