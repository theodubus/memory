<!-- socle: couche=backlog zone=publique -->
# B-0549 — Un défaut du socle déjà reçu est redemandé à l'humain : la fin de tour ne le voit pas, et une session placée sur une passation ne relit pas l'état

> statut : ouvert · origine : J-2026-12-28-B · ref : ADR-0197, B-0542, C-0036@1dd1e2aa · lu : backlog@e24fd2f9

chess-B-0172 (issue 234), vu en 0.6.0 : l'humain avait envoyé l'issue ; deux tours, dans deux sessions de suite, la lui ont redemandée. L'agent
recopiait une ligne écrite au chantier actif avant l'envoi. B-0542 se croyait clos là-dessus : l'état dit bien le défaut reçu, mais rien
ne le compare au message.

Fondé, lu dans le code :

- la fin de tour refuse une branche à supprimer que l'origine n'a plus (`engine/socle/hooks.py`), pas un défaut déjà reçu, que `recus`
  (`engine/socle/defects.py`) sait pourtant dire ;
- à une reprise, l'état s'imprime sur la tête d'avant la passation, et aucune étape de la garde ne demande de le relancer une fois la
  session placée.

Le hook ne s'ouvre que sur une preuve vue dans une session (ADR-0098@3081a5ed) : elle y est, deux fois.

## Satisfait quand

- [ ] un défaut que le dépôt du socle a reçu n'est plus jamais redemandé à l'humain
