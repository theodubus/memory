<!-- socle: couche=decisions zone=publique -->
# ADR-0167 — Une demande en attente que l'origine n'a jamais eue n'épargne plus ses fichiers protégés de la remise en état, et remettre l'index seul n'est pas une écriture

> statut : acceptée · date : 2026-12-22 · source : B-0503@1f5eb8fa, ADR-0065@88e1a34b, ADR-0098@3081a5ed, D-0098@8911447c, D-0099@f21335d7, J-2026-12-22-AJ@7fadad6c, J-2026-12-22-AO@224d01e0 · lu : decisions@d5d77480

## Contexte

L'agent remet un fichier protégé à son état du dernier commit
(ADR-0065@88e1a34b), sauf si une demande en attente le cite : c'est
peut-être ce que l'humain doit y lire. Deux mises à jour du 22 décembre s'y
sont coincées (B-0503@1f5eb8fa), ce qui est la preuve qu'ADR-0098@3081a5ed exige pour
toucher au hook :

- chez turtle_survival, un contrôle neuf refusait le push de la demande ; ses
  fichiers ne pouvaient ni partir ni se remettre, et tout ne vivait que dans
  le conteneur ;
- chez JustCook, la demande était poussée, le commit des fichiers protégés
  non. Le défaire pour corriger la demande passait par `git reset --soft`,
  permis, puis `git restore --staged .`, refusé comme une écriture.

## Décision

1. Une demande en attente que l'origine n'a jamais eue n'épargne plus rien.
   « Jamais eue » : aucun commit d'une branche distante, à l'état de la
   dernière lecture, ne touche son fichier. L'humain n'a pas pu l'y lire.
2. Dans le doute, elle épargne comme avant : un dépôt sans branche distante
   connue, où l'humain lit l'arbre de travail ; une demande privée, que
   l'origine publique ne porte jamais ; git qui échoue. Une demande à laquelle
   l'humain a répondu, même jamais poussée, épargne aussi comme avant.
3. `git restore --staged`, sans `--worktree` ni autre source que `HEAD`, ne se
   juge plus comme une écriture : il ne remet que l'index, comme `git reset --
   <chemins>`, qui passait déjà. Toute autre option se juge comme avant.
4. Les réglages de Claude Code restent hors de la remise : Théo l'a tranché
   (D-0099@f21335d7), et rien de neuf ne le rouvre. Une mise à jour qui les
   change ne se défait donc pas en entier sans lui.

Écartés : permettre à l'agent de retirer la demande pour libérer ses fichiers,
un geste de plus pour le même effet ; épargner une demande poussée depuis
moins de temps que la modification, que rien ne date sûrement.

## Conséquences

Une mise à jour dont la demande n'est jamais partie se défait par les formes
qu'ADR-0065@88e1a34b admet, un fichier à la fois en toutes lettres. Une demande
corrigée se repousse avant les fichiers qu'elle cite. Le risque d'ADR-0065
s'élargit un peu : un humain qui lit l'arbre de travail d'un clone relié à une
origine peut voir défaire ce qu'une demande jamais poussée lui soumettait. La
remise se voit dans la conversation, et ne perd que des fichiers que
l'installeur repose.

Se défait en retirant `_jamais_poussee` et `_restaure_l_index_seul` de
`engine/socle/hooks.py`.
