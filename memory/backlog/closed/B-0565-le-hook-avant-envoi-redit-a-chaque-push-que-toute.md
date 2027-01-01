<!-- socle: couche=backlog zone=publique -->
# B-0565 — Le hook avant envoi redit à chaque push que toute la copie publique part pour la première fois, jusqu'à la fusion

> statut : fait · origine : J-2027-01-01-A · lu : backlog@118634db · ref : J-2027-01-01-B

Vu dans Alarme sous la 0.7.4 (issue 253, Alarme-B-0043). Une branche met en place la copie publique et la pousse : ses 148 fichiers partent. Chaque push suivant redit que les 148 partent
pour la première fois, jusqu'à la fusion. Rejoué ici : le hook compare à la branche par défaut, jamais à ce que la branche a déjà poussé.

L'avertissement est le dernier moment où l'agent relit ce qui devient public, et un fichier publié ne se reprend pas : répété à tort, il ne se lit plus, et un fichier vraiment neuf se perd
parmi les quinze premiers noms.

## Modèle de menace

Celui de `docs/fabrication/copie-publique-specification.md` : l'avertissement donne à l'agent le dernier moment de relire ce qui devient public. Il doit nommer un fichier au push qui l'envoie,
une fois. Il peut se taire sur un fichier déjà nommé à un push d'avant, même si la CI de ce push a été annulée avant de copier. Il ne se tait pas sur un push que l'accord de l'humain ne
couvrait pas, puisque rien n'en est parti.

## Satisfait quand

- [x] un second push de la même branche ne nomme que les fichiers que le premier n'avait pas envoyés, ou rien
- [x] une liste élargie, ou un fichier neuf, se dit toujours au push qui l'envoie
