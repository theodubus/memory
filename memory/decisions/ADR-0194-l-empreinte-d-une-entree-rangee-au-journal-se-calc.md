<!-- socle: couche=decisions zone=publique -->
# ADR-0194 — L'empreinte d'une entrée rangée au journal se calcule sur ses titres remis à leur niveau d'avant (amende ADR-0053)

> statut : acceptée · date : 2026-12-24 · source : B-0536@0391326b, ADR-0053@5b55c0fa, J-2026-12-24-AC@1d87e592 · lu : decisions@3bc28553

## Contexte

L'empreinte d'une entrée couvre son titre et son corps (ADR-0053). `socle archive` range une consigne levée sous une entrée du
journal, ses titres un niveau plus bas : l'empreinte changeait sans que le texte ait changé, et la décision qui la lève, gelée par
la réponse de l'humain, était refusée pour l'avoir citée comme on le lui demande (vu chez JustCook).

## Décision

1. **L'empreinte d'une entrée archivée se calcule sur ses titres remis à leur niveau d'avant**, celui d'une entrée de son fichier
   d'origine. Une consigne ou un fait gardent ainsi leur empreinte en entrant au journal, et `socle show` donne la même avant et
   après.
2. **Celle qu'elle portait jusqu'ici une fois rangée reste acceptée**, comme ADR-0053 garde celle du texte entier : aucune citation
   écrite ne casse.

Écartés : ranger sans baisser les titres, qui ferait de la consigne une entrée du journal parmi les autres ; dispenser de contrôle
la décision qui lève, qui laisserait passer une empreinte inventée.

## Conséquences

Rien à changer dans la mémoire d'un projet. Se défait dans `empreinte_entree` (`engine/socle/memory.py`) ; les citations de l'une et
l'autre forme restent acceptées par `empreintes_entree`.
