<!-- socle: couche=decisions zone=publique -->
# ADR-0193 — La section du socle tient une fois entre ses deux marqueurs : le contrôle des instructions le juge, et l'installeur ne la double jamais

> statut : acceptée · date : 2026-12-24 · source : B-0535@8cb96b49, J-2026-12-24-AC@1d87e592 · lu : decisions@3bc28553

## Contexte

L'installeur régénère la section du socle entre deux marqueurs, et l'ajoute quand il ne les trouve pas : c'est ainsi qu'il la pose
la première fois. Un marqueur effacé par mégarde se lit donc comme une première pose, et le fichier d'instructions porte deux
sections, dont une périmée (vu chez JustCook). Aucun contrôle ne regardait les marqueurs.

## Décision

1. **`instructions.source-unique` juge aussi la section** du fichier qui fait foi, `AGENTS.md`, ou `CLAUDE.md` quand l'installeur
   l'a gardé : un marqueur de début, puis un de fin, chacun une fois et seul sur sa ligne. Un marqueur cité dans une phrase ne
   compte pas. Pas de contrôle de plus : la question est la même, ce qui fait foi.
2. **L'installeur ne pose la section que dans un fichier qui n'en a aucune trace**, ni marqueur ni titre. Sans son seul marqueur de
   début, il la retrouve à son titre et la régénère en place. Dans tout autre cas, il ne touche pas au fichier, et dit quoi
   remettre avant de le relancer.

Écartés : réparer aussi sans le marqueur de fin, où rien ne dit où reprend le texte du projet ; protéger `AGENTS.md`, dont la
partie propre au projet se récrit sans cesse.

## Conséquences

Un projet dont la section est absente ou en double voit la CI le refuser à sa mise à jour ; le message dit la réparation, un commit
ordinaire. Se défait en retirant ce jugement du contrôle, et ce cas de l'installeur.
