<!-- socle: couche=decisions zone=publique -->
# ADR-0163 — Une entrée nouvelle de la mémoire qui garde le gabarit de socle new est refusée au commit, une entrée d'avant la base non

> statut : acceptée · date : 2026-12-22 · source : B-0475@66a37f92, T-0350@c170dfaa, D-0321@3073195d · lu : decisions@61b6c4b7

## Contexte

Deux entrées du journal sont parties avec le seul gabarit de `socle new`
(J-2026-11-30-T@6841ab17, J-2026-12-16-T@702b3449) : leur texte avait été
refusé, ou écrit dans un autre fichier. Rien ne l'a dit, et la parole de Théo
qu'elles devaient garder s'est perdue. Il a retenu un contrôle
(D-0321@3073195d). Ces deux entrées sont en ajout seul : un contrôle qui les
jugerait bloquerait le dépôt pour toujours.

## Décision

Un contrôle, `memoire.gabarit`, juge à la fin du tour, au commit et en CI les
entrées que la base ne connaît pas. Il refuse celle qui garde un paragraphe
entier du gabarit de son type, dans l'une ou l'autre langue, ou un champ de sa
ligne de métadonnées. Le gabarit se lit dans le moteur : le changer change le
contrôle. Une demande garde son propre contrat, qui le faisait déjà.

Écartés : refuser le trou où qu'il soit, ce qui refuserait une phrase qui le
cite, comme B-0475@66a37f92 ; juger toute la mémoire ; un avertissement, que
l'agent lirait après avoir perdu le texte.

## Conséquences

Une entrée créée doit être remplie avant de finir le tour. Se défait en
retirant le contrôle, son défaut injecté et son témoin.
