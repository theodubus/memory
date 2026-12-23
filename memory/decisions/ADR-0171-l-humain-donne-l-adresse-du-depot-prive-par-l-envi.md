<!-- socle: couche=decisions zone=publique -->
# ADR-0171 — L'humain donne l'adresse du dépôt privé par l'environnement ou la politique, et le démarrage d'une session le clone au verrou quand il manque

> statut : remplacée · date : 2026-12-23 · source : B-0513@b97ad735, T-0369@63aef30e, ADR-0013@79585ee1, ADR-0105@6b94444a · lu : decisions@363e641f · remplacée-par : ADR-0178

## Contexte

Une session cloud part d'un conteneur neuf, qui n'a que le dépôt public. L'état
disait la mémoire privée indisponible, sans adresse ni commande (B-0513@b97ad735).
ADR-0013@79585ee1 garde l'adresse du dépôt privé hors du dépôt public, dans les
secrets de la CI, que l'agent ne lit pas.

## Décision

1. **L'adresse vient de l'humain seul** : `[private] repo` de la politique, qu'il
   écrit lui-même et qui rend ce nom public, sinon la variable d'environnement
   `SOCLE_PRIVE_DEPOT`, du nom du secret de la CI. La politique d'abord : elle est du
   projet, quand un environnement en sert souvent plusieurs. Pas le verrou, que
   l'agent écrit : il publierait sans son accord le nom d'un dépôt privé.
2. **Le démarrage clone** le dépôt privé quand il manque et que l'adresse est
   connue : avec l'accès git de la session, sans invite, soixante secondes au plus
   par étape sous le délai du démarrage (ADR-0105@6b94444a), au commit du verrou, sur
   une branche du nom de celle du dépôt public. Coupé, il ne laisse rien. Son échec
   se dit et n'arrête rien ; l'adresse ne s'écrit jamais dans la sortie. Le commit du
   verrou perdu, il prend le dernier que ce dépôt a ; un dépôt qui n'en a aucun est
   celui d'un autre projet, et ne se garde pas.
3. **`socle private recover`** fait de même hors de la CI, sans clé ; en CI, rien ne
   change.
4. **Sans adresse**, la donner est une action de l'humain, dans l'état.
5. **La reprise d'une passation** : en mode compagnon, la garde dit de lancer
   `private extract` sitôt placé, avant le premier commit. Le démarrage a cloné au
   verrou de la branche par défaut, et la branche reprise a le sien.

## Conséquences

Pas vérifié : qu'une session cloud clone un dépôt privé que rien ne lui a attaché.
La documentation de la plateforme dit que ses dépôts se choisissent à son
ouverture ; une session programmée, créée sur le seul dépôt public, pourrait donc
rester sans mémoire privée jusqu'à ce que l'agent attache le dépôt. L'atelier ne
peut pas l'essayer (un seul dépôt par session) : la première session d'Alarme le
dira, et B-0513 reste ouvert jusque-là.

Se défait en retirant `recuperer_au_demarrage` du hook de démarrage.
