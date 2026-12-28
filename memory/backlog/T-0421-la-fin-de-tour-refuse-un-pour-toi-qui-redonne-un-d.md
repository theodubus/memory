<!-- socle: couche=backlog zone=publique -->
# T-0421 — La fin de tour refuse un « Pour toi » qui redonne un défaut déjà reçu, et la reprise relance l'état une fois placée

> statut : ouvert · origine : J-2026-12-28-B · besoin : B-0549 · lu : backlog@e24fd2f9

Deux gestes : la fin de tour juge les identifiants de « Pour toi : » contre les défauts reçus, par la fonction de l'état ; la garde ajoute
« relancer `socle state` » à ses étapes, après le placement. Sans réponse du dépôt du socle dans le délai, la fin de tour laisse passer.

## Fait quand

- [ ] un test rejoue le message de chess : refusé une fois, le défaut reçu nommé avec son issue ; un défaut pas encore reçu passe
- [ ] son défaut injecté et son témoin sain sont dans `engine/socle/selftest.py`
- [ ] un test lit l'étape nouvelle de la garde, dans les deux langues, seulement quand la session se place ailleurs
