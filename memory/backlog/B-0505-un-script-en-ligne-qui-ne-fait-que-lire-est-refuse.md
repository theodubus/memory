<!-- socle: couche=backlog zone=publique -->
# B-0505 — Un script en ligne qui ne fait que lire est refusé dès qu'il cite un chemin protégé

> statut : ouvert · origine : J-2026-12-22-AJ · lu : backlog@b716951d · réserve : un appel perdu à chaque fois, le refus dit sa voie ; à rouvrir s'il arrête un travail · trié : L-0125

Vu le 22 décembre chez turtle_survival
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-22-faite.md`, gêne 5),
puis chez chess, qui lisait ainsi les notes de version à sa mise à jour : un
script passé à python par un heredoc, qui lisait un fichier du moteur, est
refusé comme une écriture. Le hook ne sait pas ce qu'un tel script fait.
Le refus du 8 décembre (J-2026-12-08-E), une écriture qui citait la commande du
socle, était un autre cas. Le prix est le même : un appel refait autrement.

Revu le 24 décembre chez turtle_survival en 0.5.0 (issue 217, turtle_survival-B-0044), et déjà le 8 décembre : un script qui
remplissait une entrée du backlog, un fichier libre, refusé parce que le texte de l'entrée citait la commande du socle, comme
presque toute entrée de la mémoire. Même cause, même prix. Le hook ne change que sur un refus qui bloque (ADR-0098), et celui-ci
ne bloque pas ; mais il revient, dans trois projets et ici. La question reposée à Théo (C-0037@c9dc4351), il laisse le hook comme
il est (D-0380@0b88f612).

Mesuré le 25 décembre chez chess en 0.5.0 (issue 226, chess-B-0161) : neuf refus en vingt et un lots, chacun refait à l'appel suivant.
Le fait est le même que celui que Théo a jugé la veille, avec un compte en plus : D-0380@0b88f612 tient.

## Satisfait quand

- [ ] Un script en ligne qui lit un fichier protégé sans l'écrire passe
- [ ] Un script en ligne qui écrit un fichier libre passe, même si son texte cite la commande du socle
