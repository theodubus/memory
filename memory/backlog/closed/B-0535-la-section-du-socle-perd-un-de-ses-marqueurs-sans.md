<!-- socle: couche=backlog zone=publique -->
# B-0535 — La section du socle perd un de ses marqueurs sans qu'un contrôle le dise, et la mise à jour la pose une seconde fois

> statut : fait · origine : J-2026-12-24-AC · lu : backlog@022c8b3d · ref : D-0381

Vu chez JustCook (issue 218, JustCook-B-0092). En récrivant sa partie propre au projet, un agent a effacé la ligne
`<!-- socle:debut … -->` d'`AGENTS.md`. Aucun contrôle ne l'a dit : une relecture l'a trouvé. Rejoué là-bas : l'installeur, qui
ne trouve pas le marqueur, ajoute la section à la fin, et le fichier la porte deux fois, dont une périmée ; le seul signe est le
budget dépassé, dont le message envoie resserrer autre chose.

## Modèle de menace

- **Ce qu'on protège** : la section du socle dans le fichier d'instructions, entière, à jour et seule. C'est elle que chaque
  session lit.
- **Ce qui arrive** : un agent qui récrit le fichier efface un marqueur, ou la section ; une fusion ou une ancienne mise à jour la
  laisse en double. Une étourderie, vue une fois, pas un contournement.
- **Ce que le contrôle arrête** : tout autre compte qu'un marqueur de début suivi d'un marqueur de fin, chacun seul sur sa ligne.
- **Ce qu'il laisse passer** : un marqueur cité dans une phrase ou en retrait ; une phrase changée entre les marqueurs, que la
  mise à jour suivante régénère.
- **Repartir** : le fichier n'est pas protégé, et seul son état présent est jugé. Une branche déjà poussée dans cet état se répare
  par un commit de plus, que le message dit.

## Satisfait quand

- [x] Une section du socle absente, en double ou privée d'un de ses marqueurs se dit avant le commit, avec ce qui la répare
- [x] Une mise à jour ne laisse jamais deux sections du socle dans les instructions
