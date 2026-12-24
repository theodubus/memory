<!-- socle: couche=backlog zone=publique -->
# T-0382 — La CI en deux moitiés : les contrôles puis la copie dans le dépôt privé, les étapes et l'auto-test dans la copie, posés par l'installeur

> statut : fait · origine : J-2026-12-23-AO · besoin : B-0518 · lu : backlog@55b05945 · ref : ce commit

`socle ci --copy` joue les contrôles, puis pousse la copie avec la clé du secret ; l'installeur pose le
workflow qui le lance, au push seulement. Dans la copie, un workflow que le moteur écrit joue les étapes
de l'adaptateur et l'auto-test, et rend son verdict sur une branche.

## Fait quand

- [x] Dans un projet à copie, la CI posée ne lance qu'un travail, au push, jugé depuis la branche par défaut
- [x] La copie part même quand un contrôle échoue, sauf si la politique, la liste des termes ou la copie elle-même sont en cause
- [x] Sans clé, ou dépôt injoignable, la CI échoue et dit quoi faire
- [x] L'auto-test ne se rejoue pas pour un moteur que la copie a déjà éprouvé
- [x] Le balayage de mutation ne se pose pas dans un projet à copie, et l'installeur le dit
- [x] Un projet sans copie ne voit rien changer à sa CI
