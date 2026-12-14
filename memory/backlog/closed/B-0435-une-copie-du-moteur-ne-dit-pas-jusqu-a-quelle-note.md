<!-- socle: couche=backlog zone=publique -->
# B-0435 — Une copie du moteur ne dit pas jusqu'à quelle note elle va : « 0.2.0 → 0.2.0 » pour vingt-huit notes, et les prompts de mise à jour ont supposé la copie en place

> statut : fait · origine : J-2026-12-08-E · lu : backlog@b26337bc · ref : ce commit

Le retour 2 de chess du 8 décembre (J-2026-12-08-E) : l'installeur a
écrit « mise à jour : moteur 0.2.0 → 0.2.0 » pour vingt-huit notes
nouvelles, et le verrou ne porte que 0.2.0 ; chez chess, son fichier de
retours, sa demande et son journal ont dû dire « 0.2.0 du 8 déc. » pour
s'y retrouver.

Vérifié : la ligne vient de la version du verrou d'avant et de
`VERSION` (`engine/socle/installer.py`, `engine/socle/__init__.py`),
qui ne bouge pas d'une distribution à l'autre tant que le socle est en
chantier ; le verrou d'un projet porte la version et l'empreinte, pas
la dernière note. L'installeur connaît pourtant les notes de la copie
d'avant (`notes_deja_lues`) : il n'imprime que les nouvelles.

Le même défaut a faussé les deux prompts de L-0076 (T-0279), le retour 4
de turtle_survival et le 6 de chess : ils situaient les copies à
`2026-11-30-a` quand elles avaient déjà `2026-11-30-d`, et faisaient
refaire ce qui l'était. Le journal de l'atelier ne disait pas que les
deux projets avaient suivi les prompts de L-0066 (J-2026-12-08-C), et
l'atelier ne lit pas leurs dépôts (C-0011@2c259378) : un prompt ne
peut savoir la copie en place que de l'agent qui le suit.

## Satisfait quand

- [x] À une mise à jour, l'installeur dit la dernière note de la copie d'avant et celle de la copie nouvelle, et l'état dit celle de la copie en place
- [x] Le prompt de mise à jour d'un pilote ne suppose pas la copie en place : la règle de `delegate-lot` le dit, et chacun de ses points ne vaut que si l'installeur imprime l'une de ses notes
