<!-- socle: couche=backlog zone=publique -->
# B-0393 — Un agent écrit encore par un script en ligne un texte qui cite un chemin protégé : un refus et un appel de plus par séance, que rien ne prévient

> statut : fait · origine : J-2026-11-28-E · ref : C-0031, ADR-0098, ce commit · lu : backlog@0cf60489

Le constat 3 du relevé d'après de chess
(`docs/fabrication/chess/cout-et-frictions-2026-11-28.md`), écarté le
28 novembre, revu sous C-0031 : une gêne se juge à ce qu'elle coûte. Le
hook de l'agent refuse un script python en ligne dont le texte cite un
chemin protégé, faute de pouvoir lire où il écrit ; son refus dit déjà
« un texte qui cite un chemin protégé s'écrit par l'outil d'écriture ».
Vu deux fois chez chess (la gêne 3 du 28 novembre, ce constat), et une
fois ici, en versant ce relevé : à chaque fois un refus et un appel de
plus.

Le hook ne change pas (ADR-0098 : ce refus n'a bloqué aucun travail) ;
ce qui manque, c'est de prévenir l'essai : la section installée
d'AGENTS.md ne dit nulle part comment l'agent écrit une entrée de la
mémoire qui cite un chemin protégé.

## Satisfait quand

- [x] la section installée d'AGENTS.md dit, avant tout refus, qu'un texte qui cite un chemin protégé s'écrit par l'outil d'écriture ou d'édition, pas par un script en ligne
