<!-- socle: couche=backlog zone=publique -->
# T-0369 — Une session neuve récupère le dépôt privé de la mémoire, ou dit la commande qui le fait

> statut : fait · origine : J-2026-12-22-BB · besoin : B-0513 · lu : backlog@b22cc2e4 · ref : ce commit

Le premier constat de B-0513. À décider dans une ADR, d'abord : où s'écrit l'adresse
du dépôt privé (la politique est à l'humain, le verrou à l'agent ; une adresse n'est
pas un secret, mais elle dit le nom d'un dépôt privé en public) ; et ce que tente le
démarrage avec l'accès de la session.

## Fait quand

- [x] Un test : le démarrage d'un clone sans le dépôt privé le récupère quand il est joignable, au commit du verrou
- [x] Un test : injoignable, l'état dit la commande à lancer, et ce qui revient à l'humain s'il en est
