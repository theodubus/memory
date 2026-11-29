<!-- socle: couche=backlog zone=publique -->
# T-0239 — Un workflow de l'atelier fait tourner la CI du socle sous Python 3.11 et 3.14, en parallèle de celle du gabarit

> statut : fait · origine : J-2026-11-29-N · besoin : B-0396 · ref : ADR-0123, ce commit · lu : backlog@6ce41f5c

Un commit : `.github/workflows/python-versions.yml`, de l'atelier seul,
lance `socle ci --base` sous Python 3.11 et 3.14, en deux travaux
parallèles, aux déclencheurs de `socle.yml` ; son test ; l'architecture
le nomme (ADR-0123). Puis la mesure, sur la CI du commit
poussé.

Le premier passage sous 3.11 trouve un défaut du plancher, corrigé dans
la tâche parce qu'il bloque son dernier critère : un projet Python sans
test n'y avertit pas (J-2026-11-29-O, note `2026-11-29-d`).

## Fait quand

- [x] `tests/test_versions_de_python.py` vérifie les déclencheurs de `socle.yml`, le plancher du lanceur et 3.14 dans la matrice, la commande de `socle.yml` dans chaque travail
- [x] l'architecture nomme le workflow, ce qu'il fait et pourquoi
- [x] la CI du commit poussé passe sous 3.11, 3.12 et 3.14, et le journal note l'attente de chaque travail et celle de la CI entière
