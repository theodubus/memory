<!-- socle: couche=backlog zone=publique -->
# B-0559 — Une étape ci_setup dont une ligne se continue par une barre oblique inverse est coupée en deux au démarrage d'une session cloud : les outils de l'adaptateur ne s'installent pas

> statut : fait · origine : J-2026-12-29-M · lu : backlog@118634db · ref : J-2026-12-29-N

Vu dans Machi-Koro sous la 0.7.0 (issue 244, Machi-Koro-B-0006), un projet en C++ dont l'adaptateur installe Qt6, CMake et Ninja. `_commandes_ci`, dans
`engine/socle/verification.py`, joint les lignes d'un bloc `run: |` par ` ; ` : une ligne qui finit par une barre oblique inverse se coupe de sa suite. La CI passe, GitHub lançant
le bloc tel quel ; seul le hook de démarrage échoue, et chaque session cloud neuve commence sans ses outils. La commande que l'état dit de relancer est celle qui échoue.

Rejoué ici sur la 0.7.2, avec les mêmes lignes. En attendant : écrire la commande sur une seule ligne.

## Satisfait quand

- [x] l'étape de Machi-Koro, écrite sur plusieurs lignes, donne au démarrage la commande que la CI lance
