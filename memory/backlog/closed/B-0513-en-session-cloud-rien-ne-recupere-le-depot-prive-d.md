<!-- socle: couche=backlog zone=publique -->
# B-0513 — En session cloud, rien ne récupère le dépôt privé de la mémoire, et rien n'exige qu'il soit poussé avant le dépôt public

> statut : abandonné · origine : J-2026-12-22-BB · ref : D-0355, D-0369 · lu : backlog@b22cc2e4

Points 4, 5 et 9 de `docs/fabrication/alarme/memoire-privee-2026-12-22.md`, rejoués
(J-2026-12-22-BB). En session cloud, le conteneur est neuf à chaque session :

- rien n'y clone le dépôt privé, l'état le dit indisponible sans dire où il est ni
  comment le récupérer, et ajoute que rien ne revient à l'humain ;
- rien n'exige que le commit privé que le verrou désigne soit poussé : le push public
  passe, la CI échoue, et le conteneur recyclé emporte la mémoire ;
- le hook refuse un push de la branche principale du dépôt privé quand elle est
  nommée, et le laisse passer sinon : aucune règle ne dit qui la pousse.

Le second perd des données : il passe d'abord. Le troisième est tranché par Théo
(D-0358@842368eb) : l'agent pousse seul la branche principale du dépôt privé, et elle seule.
T-0370 l'applique.

Fait par L-0114 : le push public attend le commit privé (ADR-0170), et le démarrage
clone le dépôt privé, ou dit la commande (ADR-0171). Reste à voir sur Alarme ce qu'une
session cloud laisse cloner, et T-0370.

**Le 23 décembre, la revue de cap 26 trouve que cette voie ne tient pas** (J-2026-12-23-X) :
le guide, le skill et `private setup` disent d'attacher le dépôt privé à chaque session
cloud, et une session à plusieurs dépôts ne charge plus aucun hook, le clone au démarrage
compris. La voie se choisit avant tout code : D-0366, qui remplace D-0361. Ce conseil est
corrigé dans les trois (T-0378).

**Sans objet depuis L-0118** (ADR-0178) : le second dépôt est retiré du socle, et Alarme garde sa mémoire dans
son dépôt privé. Le premier critère n'a jamais été vu en session cloud.

## Satisfait quand

- [ ] Une session neuve retrouve la mémoire privée sans geste de l'humain, ou dit la commande qui la récupère
- [x] Aucun push public ne part tant que le commit privé qu'il désigne n'est pas sur le dépôt privé distant
- [x] Une règle, la même pour toutes les formes de la commande, dit qui pousse la branche principale du dépôt privé
