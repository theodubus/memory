<!-- socle: couche=backlog zone=publique -->
# T-0434 — Au démarrage d'une session cloud, les lignes continuées d'un bloc run: se recollent avant d'être jointes

> statut : fait · origine : J-2026-12-29-M · besoin : B-0559 · lu : backlog@118634db · ref : J-2026-12-29-N

Dans `_commandes_ci`, recoller à la suivante une ligne qui finit par une barre oblique inverse, puis joindre comme aujourd'hui. Regarder dans la même fonction le bloc `>`, que
YAML replie par des espaces et que le moteur joint aussi par ` ; `.

## Fait quand

- [x] un test : le bloc de l'issue donne `sudo apt-get update ; sudo apt-get install -y --no-install-recommends cmake ninja-build …`, sans barre oblique
- [x] les commandes des adaptateurs maintenus ne changent pas (`test_commandes_ci_lit_les_etapes_de_chaque_adaptateur`)
