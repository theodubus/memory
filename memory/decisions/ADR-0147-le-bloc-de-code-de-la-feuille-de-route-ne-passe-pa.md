<!-- socle: couche=decisions zone=publique -->
# ADR-0147 — Le bloc de code de la feuille de route ne passe pas à la ligne ; le terminal garde sa largeur

> statut : remplacée · date : 2026-12-20 · source : B-0470@d823e1ff, T-0318@35a3e845, D-0312@fd2fbc61, D-0228@f958083b, ADR-0125@3e50944c · lu : decisions@089fb92e · remplacée-par : ADR-0151

## Contexte

La feuille de route se colle dans la conversation dans un bloc de code
(`--format markdown`), où elle garde son alignement (D-0228@f958083b).
Ce bloc portait le texte du terminal, passé à la ligne à 48 caractères
par le moteur, chaque suite sous sa colonne : une largeur que l'agent
avait choisie le 27 novembre, et que personne n'avait tranchée. Les
retours à la ligne étant dans le texte, aucun réglage de l'application
ne les défait ; sur un téléphone, l'application recoupe en plus chaque
ligne vers 35 colonnes, et le retrait de la suite se recoupe à son tour.
Théo préfère faire défiler (B-0470@d823e1ff, constat 25 de chess).

## Décision

Le format `markdown` ne passe plus à la ligne : chaque entrée tient sur
sa ligne, ses retraits gardés, son titre toujours coupé à sa tête
(`TITRE`). `texte` prend la largeur, `LARGEUR` par défaut, `None` pour ne
pas couper, que `markdown` passe ; le rendu du terminal garde `LARGEUR`.
La fin de tour, qui juge la sortie collée sous sa ligne de titre contre
celle que la commande calcule (ADR-0125@3e50944c), accepte l'une et
l'autre largeur : un agent qui colle le texte du terminal dans un bloc
n'est pas refusé. Une largeur réglable par le projet, l'autre
proposition de chess, n'entre pas : aucun humain ne l'a demandée. Les
deux valeurs attendues qui changent, Théo les a validées (D-0312@fd2fbc61).

## Conséquences

Sur un téléphone, une entrée longue se lit en faisant défiler le bloc,
ou coupée une seule fois par l'application. Le résumé de la CI porte la
même sortie. Se défait en rendant `LARGEUR` à `markdown`, et ses deux
valeurs attendues à leur texte d'avant.
