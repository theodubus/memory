<!-- socle: couche=backlog zone=publique -->
# B-0564 — La session qu'un « reprends » sans passation remplace reste dans la liste de l'humain quand la plateforme la dit blocked, et rien ne lui dit laquelle ni pourquoi

> statut : fait · origine : J-2027-01-01-A · lu : backlog@118634db · ref : J-2027-01-01-B

Vu dans 3D-chess sous la 0.7.0 (issue 252, 3D-chess-B-0029). Une session finit son lot sur une question, sans passation, et renvoie l'humain vers une session neuve. Il y écrit « Reprends » :
la session d'avant, que la plateforme dit `blocked`, reste dans sa liste, et le récap n'en dit rien.

ADR-0159@04d400ba la gardait parce que « rien ne garantit que la session neuve porte la question ». Un premier message qui demande de reprendre le garantit : c'est ce que les étapes d'une
reprise avec passation admettent déjà (ADR-0158@2da80654). Une session ouverte pour autre chose, elle, ne la porte pas.

## Satisfait quand

- [x] après un « reprends » sans passation, la session finie d'avant quitte la liste de l'humain, même si une question l'y attendait
- [x] une session ouverte pour autre chose laisse celle qui attend l'humain, et le récap la nomme avec sa raison
