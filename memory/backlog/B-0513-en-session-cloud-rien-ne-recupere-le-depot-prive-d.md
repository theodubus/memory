<!-- socle: couche=backlog zone=publique -->
# B-0513 — En session cloud, rien ne récupère le dépôt privé de la mémoire, et rien n'exige qu'il soit poussé avant le dépôt public

> statut : ouvert · origine : J-2026-12-22-BB · ref : D-0355 · lu : backlog@b22cc2e4

Points 4, 5 et 9 de `docs/fabrication/alarme/memoire-privee-2026-12-22.md`, rejoués
(J-2026-12-22-BB). En session cloud, le conteneur est neuf à chaque session :

- rien n'y clone le dépôt privé, l'état le dit indisponible sans dire où il est ni
  comment le récupérer, et ajoute que rien ne revient à l'humain ;
- rien n'exige que le commit privé que le verrou désigne soit poussé : le push public
  passe, la CI échoue, et le conteneur recyclé emporte la mémoire ;
- le hook refuse un push de la branche principale du dépôt privé quand elle est
  nommée, et le laisse passer sinon : aucune règle ne dit qui la pousse.

Le second perd des données : il passe d'abord. Le troisième attend la réponse de
Théo, à qui la question est posée dans la conversation : l'agent peut-il pousser
seul la branche principale du dépôt privé de la mémoire, et elle seule ?

Fait par L-0114 : le push public attend le commit privé (ADR-0170), et le démarrage
clone le dépôt privé, ou dit la commande (ADR-0171). Reste à voir sur Alarme ce qu'une
session cloud laisse cloner, et la réponse de Théo sur la branche principale.

## Satisfait quand

- [ ] Une session neuve retrouve la mémoire privée sans geste de l'humain, ou dit la commande qui la récupère
- [x] Aucun push public ne part tant que le commit privé qu'il désigne n'est pas sur le dépôt privé distant
- [ ] Une règle, la même pour toutes les formes de la commande, dit qui pousse la branche principale du dépôt privé
