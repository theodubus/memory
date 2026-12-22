<!-- socle: couche=backlog zone=publique -->
# T-0357 — Un échec déjà dit à l'humain, sur le même arbre, ne bloque plus la fin d'un tour suivant de la même session

> statut : fait · origine : J-2026-12-22-AJ · besoin : B-0504 · ref : D-0352, ce commit · lu : backlog@b716951d

Rejouer d'abord les trois refus, pour savoir lesquels viennent du socle. La
décision nouvelle nomme ce qu'elle change d'ADR-0061@514e0797 ; un test qui
affirme le contraire (le premier arrêt du tour suivant bloque) se demande à
Théo avant le lot.

Théo l'a validé (D-0352) : la dernière valeur attendue de
`test_une_relance_sur_un_echec_inchange_ne_bloque_plus` change, et elle seule.

## Fait quand

- [x] Un test : même session, même arbre, même échec déjà dit à l'humain, la fin du tour suivant passe avec le rapport en message
- [x] Un test : l'arbre ou l'échec changé, elle bloque
