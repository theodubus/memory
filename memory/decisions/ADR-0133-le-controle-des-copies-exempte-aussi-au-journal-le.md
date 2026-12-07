<!-- socle: couche=decisions zone=publique -->
# ADR-0133 — Le contrôle des copies exempte aussi, au journal, les lignes citées d'une consigne rangée par socle archive

> statut : acceptée · date : 2026-12-07 · source : B-0411@deb31744, T-0251@67382262, D-0262@52a4e7c6, ADR-0112@4b69daf8 · lu : decisions@6b088d3d

## Contexte

`socle archive` range au journal une consigne levée, ses lignes citées
(`>`) comprises : le texte exact de l'humain. `docs.copie` n'ignorait ces
lignes que dans le fichier des consignes (ADR-0112@4b69daf8). Chess l'a
vu le 30 novembre (B-0411@deb31744) : la source du texte, une entrée
d'un autre fichier du journal, de plus de 200 caractères, faisait
refuser le rangement ; le remplacer par un renvoi est refusé par
`memoire.ajout-seul`. Le projet ne pouvait pas commiter le rangement.

## Décision

Dans les fichiers du journal, public et privé, `docs.copie` ne lit pas
les lignes citées d'une consigne rangée sous une entrée du journal (une
entrée `C-` que la mémoire lit comme archivée) ; le reste de la consigne
rangée, et tout le reste du journal, se jugent comme avant.

## Modèle de menace

Ce que le contrôle arrête toujours : une consigne rangée dont le
contexte, hors de ses citations, recopie un paragraphe d'un autre
fichier ; une citation, au journal, hors d'une consigne rangée ; une
doc vivante qui recopie la parole de l'humain, refusée contre sa source
au journal, que l'exemption ne touche pas.

Ce qu'il laisse passer : une citation d'une consigne rangée identique à
un paragraphe d'ailleurs. Elle ne diverge pas : le journal est en ajout
seul, et le texte exact d'une consigne ne change jamais
(`memoire.ajout-seul`). Une entrée `C-` fabriquée au journal pour y
cacher une copie n'y gagne rien : la copie qu'elle cacherait est au
journal, qui ne change plus, et la doc vivante qu'elle recopie reste
seule à pouvoir diverger, sans rien qui la fasse diverger de sa source.

Comme pour ADR-0112@4b69daf8, l'exemption n'a pas de témoin dans
l'auto-test : les tests de `tests/test_consignes.py` la jugent, la
consigne rangée comme le refus gardé.

## Conséquences

Une consigne levée se range au journal et le rangement se commite. Pour
le défaire : retirer `sans_citations_des_consignes_rangees` de
`engine/socle/checks_docs.py` et son appel, et la classe
`TestCopieRangee` de `tests/test_consignes.py`.
