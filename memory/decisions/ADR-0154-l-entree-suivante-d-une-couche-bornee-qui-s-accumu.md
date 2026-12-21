<!-- socle: couche=decisions zone=publique -->
# ADR-0154 — L'entrée suivante d'une couche bornée qui s'accumule s'estime à la plus longue de ses cinq dernières

> statut : acceptée · date : 2026-12-21 · source : B-0405@4b255945, T-0333@e34aad78 · lu : decisions@591f268a

## Contexte

B-0405@4b255945 : la mémoire canonique de chess était à 19 996 octets sur
20 000 le 29 novembre, et le fichier des consignes de l'atelier à 23 583
sur 24 000 le 21 décembre ; l'état n'en disait rien, et le refus de
`memoire.budgets` ne tombe qu'au commit de l'entrée suivante. T-0333@e34aad78
fait prévenir l'état avant ce refus, sur une estimation de la taille de
l'entrée suivante, à choisir.

Deux couches s'accumulent sous un budget : la mémoire canonique et les
consignes, chacune en un fichier où les entrées ne font que s'ajouter.
Les autres ne débordent pas ainsi : le chantier actif se récrit, le
journal continue dans un fichier suivant (ADR-0022@324d683a), et les décisions,
les demandes et le backlog ont un fichier par entrée.

Mesuré sur la mémoire de l'atelier ce jour, entrée par entrée dans
l'ordre du fichier, la taille de chaque entrée comparée à l'estimation
faite sur celles qui la précèdent :

| Estimation | Canonique (26 faits) | Consignes (39) |
| --- | --- | --- |
| la plus longue des 3 dernières | 16 sur 23 | 29 sur 36 |
| la plus longue des 5 dernières | 15 sur 21 | 30 sur 34 |
| la plus longue des 8 dernières | 14 sur 18 | 28 sur 31 |
| la moyenne de toutes | 6 sur 21 | 21 sur 34 |

## Décision

1. **L'entrée suivante s'estime à la plus longue des cinq dernières
   entrées de la couche**, dans l'ordre du fichier, chacune comptée avec
   la ligne vide qui la sépare de la précédente. La moyenne laisse passer
   une entrée sur deux ; la plus longue de toutes garderait l'avertissement
   allumé sur une entrée ancienne hors norme (une consigne de 1 575 octets,
   ici, qui en réunit plusieurs) ; cinq suivent la façon d'écrire du moment.
   Sans aucune entrée à mesurer, l'estimation est de 600 octets, la
   moyenne des consignes de l'atelier.
2. **L'état prévient** quand la taille du fichier plus l'estimation dépasse
   le plus bas des budgets qui le couvrent, ceux que `memoire.budgets`
   juge : une ligne par couche, avec ce qui demande d'agir, qui dit la
   taille, le budget, l'estimation et la voie. Un avertissement, jamais
   un échec : le refus reste celui du contrôle.
3. **La voie dépend de la couche.** La mémoire canonique : archiver dans
   le journal les faits qui ne servent plus, les réfutés d'abord, ou
   demander à l'humain un budget plus grand. Les consignes, dont le texte
   ne se resserre pas : ranger les levées (`socle archive`) quand il y en
   a ; sinon demander à l'humain un budget plus grand, ou de lever celles
   qui ne valent plus. Relever un budget assouplit un garde-fou : une
   demande.
4. **La zone privée se juge comme la publique**, sous les budgets de son
   miroir public et les siens, quand elle se lit ici ; chiffrée, elle ne
   se mesure pas. La ligne n'en nomme que le chemin, les tailles et, pour
   les consignes, le nombre des levées : ni identifiant ni contenu.

## Conséquences

Une couche qui approche de son budget se voit à chaque démarrage, une
entrée avant le refus dans la plupart des cas ; une entrée plus longue
que les cinq précédentes peut encore être refusée sans avertissement, ce
que la mesure ci-dessus chiffre. Le nombre d'entrées mesurées et
l'estimation par défaut sont deux constantes de `engine/socle/state.py`
(`ENTREES_MESUREES`, `ENTREE_SANS_MESURE`) : les changer, ou retirer la
ligne, ne touche à aucun format ni à aucun contrôle.
