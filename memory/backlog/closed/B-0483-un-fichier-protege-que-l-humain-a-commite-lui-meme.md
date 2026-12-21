<!-- socle: couche=backlog zone=publique -->
# B-0483 — Un fichier protégé que l'humain a commité lui-même, depuis l'éditeur web de GitHub, n'a pas de chemin pour entrer : une quinzaine d'appels à chess pour le faire approuver

> statut : fait · origine : J-2026-12-21-X · ref : B-0466, B-0434, ce commit · lu : backlog@ec8caed0

Vu en usage réel le 21 décembre (le constat 26 de chess,
`docs/fabrication/chess/mise-a-jour-2026-12-21.md`), sur le chemin que
l'atelier avait lui-même indiqué à Théo : déclarer les entrées de la revue
de cap dans l'adaptateur de chess par l'éditeur web de GitHub, depuis son
téléphone. L'éditeur a ouvert une branche à lui, `main` étant protégée, et
`socle approve` demande un terminal, que Théo n'a pas. Il a fallu à
l'agent de chess une quinzaine d'appels pour faire approuver ce fichier
protégé déjà commité : `socle new request --protected` ne liste que ce qui
a changé depuis le dernier commit (`lignes_d_empreinte`,
`engine/socle/cli.py`), et la ligne s'est écrite à la main ; le hook a
refusé de restaurer l'adaptateur que citait la demande en attente pendant
que git refusait la fusion avec ce fichier indexé, chaque voie bloquée par
l'autre ; le hook avant commit refusait la fusion tant que la demande
n'était pas poussée, puis encore dans une copie détachée, faute d'une
branche suivie. Chess propose une option qui prend un commit ou une
branche, et ce chemin écrit dans un skill.

## Satisfait quand

- [x] Un fichier protégé que l'humain a commité lui-même, sur une branche à lui, entre dans la branche de l'agent et se fait approuver en quelques appels, par un chemin qu'un skill écrit, sans terminal pour l'humain
