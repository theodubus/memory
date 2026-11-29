<!-- socle: couche=decisions zone=publique -->
# ADR-0123 — La CI sous Python 3.11 et 3.14 est un workflow de l'atelier, hors du gabarit : un projet garde une seule version

> statut : acceptée · date : 2026-11-29 · source : B-0396@c9960e79, D-0252@45dbd9e9, ADR-0001@692e0dfc, ADR-0040@0f8b7bb0, ADR-0055@e49f4839 · lu : decisions@b1d4f134

## Contexte

Le moteur promet Python 3.11 ou plus récent (ADR-0001@692e0dfc), et la
machine de Théo est en 3.14 ; la CI de ce dépôt ne fait tourner la suite
que sous 3.12. Deux défauts propres à 3.14 sont passés ainsi
(J-2026-10-22-G@63c5c95e, J-2026-11-28-M@3f0465ba) ; rien ne vérifie le plancher. Théo
retient, à la revue de cap 13, une CI aussi sous 3.11 et 3.14, « si c'est
faisable en parallèle et que l'attente totale ne change pas » (D-0252@45dbd9e9).

Cette CI, `.github/workflows/socle.yml`, est ce que l'installeur écrit
depuis le gabarit du produit, `engine/socle/templates/socle.yml`, et elle
est protégée. Trois voies :

- la matrice dans le gabarit : chaque projet installé ferait tourner sa
  propre suite sous trois Pythons qu'il n'a pas choisis, et paierait trois
  fois ses minutes de CI ; la version de Python d'un projet est la sienne,
  et la promesse d'ADR-0001 tient au moteur, qui se fabrique et se teste
  ici ;
- la matrice dans la seule copie de l'atelier : elle ne serait plus ce
  que le gabarit produit, l'installeur relancé l'effacerait, et le fichier
  est protégé, un geste de Théo à chaque retouche ;
- un workflow propre à l'atelier, hors du produit, comme
  `distribution.yml` (ADR-0040@0f8b7bb0).

## Décision

1. *Le workflow.* `.github/workflows/python-versions.yml`, de ce dépôt
   seul, fait tourner sous Python 3.11 et 3.14, en deux travaux
   parallèles (`fail-fast: false`), la commande de `socle.yml` :
   `python3 .socle/socle ci --base "$BASE"`, les capacités de
   l'adaptateur, tous les contrôles contre la base et l'auto-test.
   `socle.yml` garde 3.12, et le gabarit ne change pas : aucun projet
   ne reçoit rien. Ni le résumé de la suite du projet, que `socle.yml`
   écrit déjà, ni l'étape de la mémoire privée, que ce dépôt n'a pas : un
   dépôt qui en choisirait une la recopierait.
2. *Ce qui le tient.* `tests/test_versions_de_python.py` vérifie que ses
   déclencheurs sont ceux de `socle.yml`, donc qu'une branche jetable
   n'y est pas jugée à l'envoi (ADR-0055@e49f4839), que sa matrice porte
   le plancher que le lanceur du produit exige et 3.14, et que chaque
   version lance la même commande.
3. *La fusion.* L'ensemble de règles de GitHub n'exige que le travail de
   `socle.yml`. L'agent qui fusionne sa pull request (D-0092@42266c33) attend
   toutes les exécutions du commit de tête (`gh run list --commit`), et
   la ligne CI de l'état dit la pire : un échec sous 3.11 ou 3.14 arrête
   sa fusion. Exiger aussi ces deux travaux est un réglage de GitHub, que
   Théo fait s'il le veut ; rien ne l'attend.
4. *Le retrait.* Retirer une version de la matrice, ou le workflow,
   retire une exécution de la suite : comme la suppression d'un test, une
   demande validée (politique, point 2), le test du point 2 changeant
   alors sa valeur attendue.

## Conséquences

Une CI complète coûte trois fois ses minutes, sur un dépôt public ; son
attente est celle du plus lent des trois travaux, mesurée au premier
envoi et notée au journal. Les tests qui restreignent le `PATH` des hooks
git les font tourner sur le Python du système du runner, quelle que soit
la version de la matrice : la matrice juge le moteur que lancent la CI et
les tests, pas ces hooks-là. Se défait en retirant le workflow et son
test, sur une demande validée.
