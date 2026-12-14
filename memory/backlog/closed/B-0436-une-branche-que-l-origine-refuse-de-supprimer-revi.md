<!-- socle: couche=backlog zone=publique -->
# B-0436 — Une branche que l'origine refuse de supprimer revient deux fois à l'humain, et sa raison garde une ligne de négociation de git qui ne lui dit rien

> statut : fait · origine : J-2026-12-08-E · lu : backlog@b26337bc · ref : ce commit

Le retour 1 de turtle_survival du 8 décembre (J-2026-12-08-E), vu six
fois dans ce projet : à la reprise d'une passation, `socle
prune-branches` tente la branche de la session d'avant, que l'origine
d'une session cloud refuse (HTTP 403). « Ce qui revient à l'humain »
liste alors deux actions pour un seul geste : le besoin `pour : humain`
que l'agent ouvre, comme le demande la section du socle (« Avant de
conclure »), et l'action que l'état dérive lui-même de la branche
refusée. La raison du refus porte aussi « fatal: --negotiate-only needs
one or more --negotiation-tip=* ».

Vérifié : `a_faire` (`engine/socle/human.py`) dérive « supprimer la
branche distante … » avec la raison gardée, sans regarder le backlog ;
`raison_du_refus` (`engine/socle/branches.py`) garde les lignes qui
commencent par `fatal:`, dont celle de la négociation de git. Cette
ligne, vue dans l'atelier le 26 novembre, avait été écartée comme
bénigne, à revoir si elle gênait (J-2026-11-26-K) : elle revient chez
un pilote. Théo, dans l'atelier, ne veut pas qu'on lui dise le refus du
proxy en session cloud (C-0025@76701895).

Deux voies, que la tâche choisit : l'état reconnaît le besoin qui nomme
la branche, ou la section du socle exempte de son besoin `pour :
humain` ce que l'état calcule lui-même.

## Satisfait quand

- [x] Une branche que l'origine a refusé de supprimer ne revient qu'une fois dans ce qui revient à l'humain
- [x] La raison gardée d'un refus ne porte pas la ligne de négociation de git
