<!-- socle: couche=backlog zone=publique -->
# T-0325 — La revue de cap générique dans le produit : sa spécification, un skill posé par l'installeur, tous les N lots, un relecteur sans contexte, au plus trois suggestions

> statut : fait · origine : J-2026-12-20-AL · ref : D-0323@f86da1f7, ce commit · besoin : B-0466 · lu : backlog@6789b96b

Sur D-0323@f86da1f7 : la revue de cap de l'atelier (le skill
`direction-review` de ce dépôt) rendue générique dans le produit. La
spécification d'abord, dans le lot : ce que juge le relecteur (le cap
contre l'objectif écrit du projet), son rendez-vous (tous les N lots,
réglable par le projet), son dossier, ce qu'il rend (au plus trois
suggestions, preuves à l'appui, que l'humain retient ou écarte) et où
cela s'écrit. Puis un skill posé par l'installeur, son réglage, et le
rendez-vous que l'état signale quand il est dû.

## Fait quand

- [x] La spécification de la revue de cap du produit est écrite et dit son rendez-vous, son dossier et ce qu'elle rend
- [x] Un test : l'installeur pose le skill de la revue de cap dans un projet
- [x] Un test : l'état signale la revue de cap due après N lots clos depuis la dernière, N réglable, et ne la signale pas avant
- [x] Les notes de version, française et anglaise, et le guide disent la revue de cap
