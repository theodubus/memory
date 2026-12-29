<!-- socle: couche=backlog zone=publique -->
# T-0434 — Au démarrage d'une session cloud, les lignes continuées d'un bloc run: se recollent avant d'être jointes

> statut : ouvert · origine : J-2026-12-29-M · besoin : B-0559 · lu : backlog@118634db

Dans `_commandes_ci`, recoller à la suivante une ligne qui finit par une barre oblique inverse, puis joindre comme aujourd'hui. Regarder dans la même fonction le bloc `>`, que
YAML replie par des espaces et que le moteur joint aussi par ` ; `.

## Fait quand

- [ ] un test : le bloc de l'issue donne `sudo apt-get update ; sudo apt-get install -y --no-install-recommends cmake ninja-build …`, sans barre oblique
- [ ] les commandes des adaptateurs maintenus ne changent pas (`test_commandes_ci_lit_les_etapes_de_chaque_adaptateur`)
