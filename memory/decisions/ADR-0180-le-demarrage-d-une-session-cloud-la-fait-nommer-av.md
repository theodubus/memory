<!-- socle: couche=decisions zone=publique -->
# ADR-0180 — Le démarrage d'une session cloud la fait nommer avec la première action de l'agent

> statut : acceptée · date : 2026-12-23 · source : B-0520@e25855cd, J-2026-12-23-AM@4797f5d2 · lu : decisions@989cc8ae

## Contexte

Théo voit des sessions qui travaillent sans leur nom, parfois jusqu'au bout. ADR-0141@dd856537
fait nommer la session au premier tour, mais la règle n'est écrite que dans `socle-resume` :
elle attend que l'agent charge ce skill, ce qu'il fait après avoir commencé, ou jamais. Dans
la session du 23 décembre, bien tenue, le nom est venu au vingt-quatrième appel d'outil.

## Décision

Le hook de démarrage, à l'ouverture d'une session cloud (`source` à `startup`), met en tête de
l'état une ligne qui la fait nommer avec la première action : la commande, l'outil et
l'identifiant de la session, qu'il faudrait sinon demander. Le sujet vient du message reçu,
même provisoire ; la fin du tour le corrige déjà. Reprise ou compactée, la session a son nom,
et la ligne ne revient pas. `socle-resume` garde son étape, pour une session dont le hook n'a
pas tiré.

La commande `session-title running` reste le seul chemin : c'est elle qui lit l'heure de départ,
et qui dit une fois à une session sans passation d'archiver les finies (ADR-0159@04d400ba).

Écartés : donner le nom tout fait, qui contournerait cette commande ; refuser les autres
outils tant que le nom manque, un refus du hook de l'agent sans preuve qu'une ligne ne suffit
pas (ADR-0098@3081a5ed).

## Conséquences

Environ 330 octets de plus au démarrage d'une session cloud, sur la part de l'état. Si une
session nommée ainsi travaille encore sans nom, la ligne ne suffit pas, et le refus se
rouvre avec cette preuve. Se défait en retirant `a_nommer`.
