<!-- socle: couche=backlog zone=publique -->
# B-0549 — Un défaut du socle déjà reçu est redemandé à l'humain : la fin de tour ne le voit pas, et une session placée sur une passation ne relit pas l'état

> statut : fait · origine : J-2026-12-28-B · ref : ADR-0197, B-0542, C-0036@1dd1e2aa, ce commit · lu : backlog@e24fd2f9

chess-B-0172 (issue 234), vu en 0.6.0 : l'humain avait envoyé l'issue ; deux tours, dans deux sessions de suite, la lui ont redemandée. L'agent
recopiait une ligne écrite au chantier actif avant l'envoi. B-0542 se croyait clos là-dessus : l'état dit bien le défaut reçu, mais rien
ne le compare au message.

Fondé, lu dans le code :

- la fin de tour refuse une branche à supprimer que l'origine n'a plus (`engine/socle/hooks.py`), pas un défaut déjà reçu, que `recus`
  (`engine/socle/defects.py`) sait pourtant dire ;
- à une reprise, l'état s'imprime sur la tête d'avant la passation, et aucune étape de la garde ne demande de le relancer une fois la
  session placée.

Le hook ne s'ouvre que sur une preuve vue dans une session (ADR-0098@3081a5ed) : elle y est, deux fois.

## Modèle de menace

La fin de tour gagne un refus, une fois par tour, sur un fait que l'état calcule déjà.

- **Arrêté** : un défaut reçu, pas encore clos, que « Pour toi : » cite nu, collé au nom du projet, ou dans le titre du lien d'une issue.
- **Ce qui passe** : un défaut décrit sans son identifiant ; un message redonné tel quel au second essai, que l'humain lit avec le constat ;
  tout, sans réponse du dépôt du socle.
- **Refus à tort possible** : « Pour toi : » qui cite un défaut reçu pour dire autre chose que l'envoyer. Il coûte un message de plus, et
  la raison dit quoi faire : le clore.
- **Ce qu'un tiers y peut** : rien de plus qu'avec la marque (ADR-0197@fa713f72). La raison ne porte qu'un identifiant du projet et un
  numéro ; le nom du projet part déjà dans cette requête, au démarrage.

## Satisfait quand

- [x] un défaut que le dépôt du socle a reçu n'est plus jamais redemandé à l'humain
