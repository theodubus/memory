<!-- socle: couche=backlog zone=publique -->
# T-0381 — La copie : la section de la politique, l'arbre qui part, ses exclusions et ses fuites, avec leurs défauts injectés

> statut : ouvert · origine : J-2026-12-23-AO · besoin : B-0518 · lu : backlog@55b05945

Le module `public_copy.py` : la section `[public_copy]` de la politique, l'arbre exact qui part à une
révision, son commit sans parent, et la relecture de tout ce qui part. Selon
`docs/fabrication/copie-publique-specification.md`, section « La copie », et ADR-0181.

## Fait quand

- [ ] L'arbre qui part ne contient que les fichiers des motifs, le moteur, les adaptateurs et un workflow ; jamais la mémoire, les instructions de l'agent, la politique ni un workflow du projet
- [ ] Un motif qui couvre un fichier qui ne part jamais, une section illisible, ou le dépôt lui-même pour cible est refusé
- [ ] Un terme privé ou un secret reconnaissable, dans un fichier qui part ou son nom, arrête la copie
- [ ] Avant un push, le hook dit les fichiers qui partiraient pour la première fois
- [ ] Chaque refus a son défaut injecté et son témoin sain
