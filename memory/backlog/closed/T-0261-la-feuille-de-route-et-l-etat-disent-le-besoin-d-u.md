<!-- socle: couche=backlog zone=publique -->
# T-0261 — La feuille de route et l'état disent le besoin d'une tâche prête, et la feuille le nombre des autres prêtes de ce besoin

> statut : fait · origine : J-2026-12-05-A · besoin : B-0423 · lu : backlog@c68c35ac · après : D-0267 · ref : ce commit

`rendu` et `Forme` (roadmap.py) portent le besoin de la tâche prête et le
compte des autres ; la ligne « tâche prête » de l'état (memory.py) ajoute
son besoin. Des valeurs attendues changent (`test_suite_du_projet.py`,
`test_ordre.py`, `test_structure.py`, `test_demarrage.py`) : une demande
les nomme, avant le lot.

## Fait quand

- [x] Un test de la feuille et un de l'état affirment le besoin et le compte
