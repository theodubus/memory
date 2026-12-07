<!-- socle: couche=backlog zone=publique -->
# B-0411 — socle archive range au journal une consigne levée dont la source est au journal, et docs.copie refuse le doublon de son texte exact, sans issue

> statut : fait · origine : J-2026-11-30-R · lu : backlog@5646fa13 · ref : D-0262, ADR-0112@4b69daf8, ce commit

Relevé par chess, avant sa mise à jour du 30 novembre ; Théo le fait
ranger pour la reprise (D-0262). `socle archive` range au journal une
consigne levée avec son texte exact, ses lignes citées (`>`) comprises.
Quand la source de ce texte, de plus de 200 caractères, est une entrée
du journal, `docs.copie` refuse le doublon ; le remplacer par un renvoi
est refusé par `memoire.ajout-seul`. `docs.copie`
(`engine/socle/checks_docs.py`) n'ignore les lignes citées d'une
consigne que dans le fichier des consignes (ADR-0112@4b69daf8). D'ici
là, le projet ne commite pas le rangement de la consigne en cause.

## Satisfait quand

- [x] Une consigne levée dont le texte exact est cité au journal se range au journal par `socle archive`, et le rangement se commite
