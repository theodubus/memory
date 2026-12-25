<!-- socle: couche=decisions zone=publique -->
# ADR-0196 — L'index des décisions et du backlog s'imprime par pages que l'agent voit en entier, les titres coupés seulement quand il dépasse une page

> statut : acceptée · date : 2026-12-25 · source : B-0539@16b0efdf, D-0382@6d4fad73, ADR-0116@7b8efddd · lu : decisions@0895acc5

## Contexte

L'agent lit l'index des décisions avant d'en prendre une. Claude Code ne montre en entier que 30 000 caractères d'une commande ; au-delà,
il range la sortie dans un fichier et n'en montre que 2 Ko. L'index en fait 29 238 ce 25 décembre, pour 195 décisions, et gagne quelque
150 caractères par décision (B-0539@16b0efdf). Passé le seuil, l'agent déciderait sans l'avoir lu, sous une empreinte qui prouve le
contraire. Couper les titres, ou taire les décisions remplacées, ne fait que reculer le seuil.

## Décision

1. **L'index s'imprime par pages de 28 000 caractères au plus**, tout compris : `socle show --index decisions|backlog`, et `--page N`
   pour les suivantes. La marge sous 30 000 va à ce que `socle new` imprime avec lui.
2. **Tant qu'il tient en une page, rien ne change** : titres entiers, aucune ligne de plus.
3. **Au-delà, les titres se coupent à 100 octets**, puis viennent les pages. La coupe évite d'abord la seconde page, un appel de plus à
   chaque lecture : 23 224 caractères aujourd'hui, en une page, jusqu'à quelque 230 décisions.
4. **Ce qui manque se dit en fin de page**, avec la commande qui le rend : `socle show <ID>` pour un titre, `--page N` pour la suite.
5. **L'empreinte reste celle des titres entiers** (ADR-0116@7b8efddd) : toute citation déjà écrite vaut encore. Elle prouve une
   consultation, pas chaque page lue.

Écartés : une empreinte par page, qui changerait la preuve de lecture pour un oubli que la fin de page prévient ; taire les décisions
remplacées, dont le titre dit parfois ce qui a été essayé ; un seuil réglable, que rien ne demande.

## Conséquences

L'agent voit toutes les décisions, quel que soit leur nombre, en une commande par page. Le même traitement vaut pour le backlog, loin
du seuil. Un agent qui montrerait moins de 28 000 caractères couperait encore : `PAGE_INDEX` (`engine/socle/memory.py`) se baisse alors.
Pour défaire : rendre à `cli._texte_index` les lignes de `memoire.lignes_index`, et retirer `pages_index` et `--page`.
