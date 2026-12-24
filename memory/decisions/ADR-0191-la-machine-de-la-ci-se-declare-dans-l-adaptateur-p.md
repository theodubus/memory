<!-- socle: couche=decisions zone=publique -->
# ADR-0191 — La machine de la CI se déclare dans l'adaptateur, par ci_runner ; sans elle, la dernière Ubuntu de GitHub

> statut : acceptée · date : 2026-12-24 · source : B-0531@5d624888, ADR-0052@1e39f204, ADR-0181@b3454be7 · lu : decisions@b0bade1f

## Contexte

Les workflows que pose le socle tournent sur `ubuntu-latest`, que GitHub fait passer d'une version d'Ubuntu à l'autre sans que
le projet n'y touche : la 26.04 le 24 décembre 2026, dans une CI d'ici. Alarme, dont les outils dépendent de cette version, ne pouvait pas la choisir :
ces fichiers sont protégés, et l'installeur les récrit.

## Décision

1. **Une clé de l'adaptateur, `ci_runner`**, dit la machine (`runs-on`) des quatre workflows du socle. Elle vit à côté de
   `ci_setup`, dont elle partage la raison : ce que la CI doit être pour les outils de ce langage. Une copie qui la porte est une
   copie adaptée, que la mise à jour garde (ADR-0052@1e39f204), et la copie publique, qui reçoit les adaptateurs, la lit sans
   autre réglage (ADR-0181@b3454be7).
2. **Sans elle, rien ne change** : `ubuntu-latest`, à l'octet.
3. **Avec plusieurs adaptateurs**, un seul travail tourne : la première clé déclarée l'emporte, celle du principal d'abord.
4. **La valeur n'est pas jugée** : elle est écrite entre guillemets, et GitHub dit lui-même qu'il ne connaît pas une machine.

Écartés : fixer une version dans les gabarits, qui vieillirait pour tous jusqu'à son retrait par GitHub ; une section de la
politique, qui porte les accords de l'humain et non les outils ; une matrice de versions, que personne ne demande (ADR-0123@b5ee600d).

## Conséquences

Un projet qui fixe sa version devra la changer quand GitHub la retirera ; la spécification des adaptateurs le dit. Se défait en
retirant la clé des adaptateurs, puis la fonction `workflow_adapte` de l'installeur.
