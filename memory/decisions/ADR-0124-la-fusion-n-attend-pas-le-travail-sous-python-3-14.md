<!-- socle: couche=decisions zone=publique -->
# ADR-0124 — La fusion n'attend pas le travail sous Python 3.14 : son verdict se lit à l'annonce du lot suivant ; le point 3 d'ADR-0123 complété

> statut : acceptée · date : 2026-11-29 · source : C-0033@766ebf10, ADR-0123@b5ee600d, D-0252@45dbd9e9, D-0092@42266c33, J-2026-11-29-P@6c564525 · lu : decisions@50acff0f

## Contexte

ADR-0123@b5ee600d fait tourner la CI de ce dépôt aussi sous Python 3.11
et 3.14, dans `python-versions.yml`, en parallèle de `socle.yml` sous
3.12. Théo l'avait retenue « si c'est faisable en parallèle et que
l'attente totale ne change pas » (D-0252@45dbd9e9). Son point 3 fait
attendre à l'agent qui fusionne sa pull request (D-0092@42266c33)
toutes les exécutions du commit de tête, donc le plus lent des trois
travaux.

La mesure de J-2026-11-29-P@6c564525 mettait l'écart de 3.14 sur le
compte du runner, sur une seule mesure saine. Les deux envois suivants,
travail par travail sur GitHub, le démentent :

| Commit, événement | 3.12 | 3.11 | 3.14 |
| --- | --- | --- | --- |
| `d2fb59ed`, push | 12 min 35 s | 11 min 24 s | 15 min 32 s |
| `d2fb59ed`, pull request | 18 min 17 s | 9 min 57 s | 14 min 17 s |
| `f5b46497`, push sur `main` | 13 min 50 s | 12 min 50 s | 18 min 56 s |

3.11 finit toujours avant 3.12 ; 3.14 la dépasse de trois à cinq
minutes, sauf quand le runner de 3.12 traîne. Théo tranche à la reprise
suivante : « 3.14 hors de l'attente » (C-0033@766ebf10).

## Décision

Le point 3 d'ADR-0123, tel que C-0033 le change ; le reste d'ADR-0123
vaut tel qu'écrit, le workflow et sa matrice compris.

1. *L'attente.* Avant la fusion comme après, l'agent attend les
   exécutions du commit attendu (`gh run list --commit <sha>`), sauf le
   travail « Socle sous Python 3.14 » de `python-versions.yml` : de ce
   workflow, il attend le travail sous 3.11 (`gh run view <id> --json
   jobs`). Un échec déjà connu sous 3.14 arrête la fusion, comme avant :
   ce qui sort de l'attente, c'est l'attente, pas le verdict.
2. *Le verdict.* Il se lit à l'annonce du lot suivant, sur le commit de
   fusion : la ligne « CI » de l'état, tant que la tête locale est ce
   commit, ou `gh run list --commit <sha>`. Encore en cours, il se relit
   avant la fusion suivante. Un échec est un défaut vu en usage réel,
   sur le Python de Théo : une tâche, un correctif, que le lot annoncé
   prend.
3. *Ce qui le tient.* Le skill de l'atelier `delegate-lot` le dit, en
   nommant le travail comme le workflow le nomme ;
   `tests/test_versions_de_python.py` vérifie que ce nom, rendu pour
   3.14, est bien celui que le skill laisse de côté, pour qu'un travail
   renommé n'y revienne pas sans bruit.
4. *GitHub.* Exiger le travail sous 3.14 dans l'ensemble de règles de la
   branche par défaut irait contre C-0033 ; exiger celui sous 3.11 reste
   un réglage que Théo fait s'il le veut.

## Conséquences

L'attente d'une CI complète redevient celle de `socle.yml`, 3.11 finissant
avant elle sur les trois mesures. Un défaut propre à 3.14 se voit au plus
un lot plus tard, après sa fusion sur `main` ; la distribution publie
alors le moteur qui le porte, et le correctif suit dans le lot annoncé.
Les minutes de CI ne changent pas : 3.14 tourne toujours à chaque envoi.
Se défait en retirant le point du skill et le test qui le tient, sur la
parole de Théo qui lève C-0033.
