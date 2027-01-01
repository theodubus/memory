<!-- socle: couche=backlog zone=publique -->
# T-0441 — La fin de tour ne prend plus pour une branche à supprimer un nom que porte le code ou un fichier du dépôt

> statut : fait · origine : J-2027-01-01-A · besoin : B-0529 · lu : backlog@118634db · ref : ce commit

`branches_a_supprimer_citees` (`engine/socle/links.py`) : un nom que « branche » n'introduit pas, et que porte le code ou un fichier du dépôt, ici ou sur la branche par défaut, n'est pas une
branche. Les tests d'avant ne changent pas.

## Fait quand

- [x] la phrase de l'issue 253 passe, pour un test que la branche a déjà retiré comme pour une fonction, une valeur ou un fichier
- [x] « supprimer la branche `x` » juge toujours `x`, même si le code porte ce nom
- [x] une branche que l'origine n'a plus reste signalée, avec ou sans le mot juste avant elle
