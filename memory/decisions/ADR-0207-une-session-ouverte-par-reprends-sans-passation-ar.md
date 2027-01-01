<!-- socle: couche=decisions zone=publique -->
# ADR-0207 — Une session ouverte par « reprends » sans passation archive aussi la session blocked ou review_ready du projet, et le récap nomme chaque session laissée ouverte (amende ADR-0159)

> statut : acceptée · date : 2027-01-01 · source : B-0564@5a421164, T-0439@745514d8, ADR-0159@04d400ba, ADR-0158@2da80654, J-2027-01-01-A@a00b24ee · lu : decisions@6e4e47b1

## Contexte

ADR-0159@04d400ba fait archiver, par une session ouverte sans passation, les seules sessions que la plateforme dit `completed` : « rien ne garantit que la session neuve porte la question »
qu'une autre a posée à l'humain. Chez 3D-chess, une session a fini son lot sur une question, sans passation, et renvoyé l'humain vers une session neuve. Il y a écrit « Reprends », et la
session d'avant est restée dans sa liste (issue 252). La reprise d'une passation, elle, archive cette session, même si une question y attend (ADR-0158@2da80654).

Le fait nouveau : un premier message qui demande de reprendre dit que la session porte la suite, la question comprise. Seul l'agent lit ce message ; `socle session-title` ne le voit pas.

## Décision

Le rappel d'ADR-0159 garde sa règle, et ajoute deux phrases :

1. **Si le premier message de l'humain demande de reprendre**, la session archive aussi celle qui est `blocked` ou `review_ready`, aux mêmes conditions. Elle redit dans son récap ce que le
   dernier message de l'autre demande encore à l'humain : sans passation, la question peut n'être que là.
2. **Le récap nomme chaque session du projet laissée ouverte** sans qu'elle travaille, avec la raison.

Écarté : archiver sans regarder le premier message. Une session ouverte pour autre chose ne porte pas la question, et l'humain la perdrait de vue. Écarté aussi : exiger une passation de toute
session qui finit sur une question, ce qu'ADR-0159 a déjà refusé.

## Conséquences

Un `list_events` de plus par session qui attendait l'humain. `unarchive_session` rend la conversation. Se défait en retirant les deux phrases du rappel, dans les deux langues.
