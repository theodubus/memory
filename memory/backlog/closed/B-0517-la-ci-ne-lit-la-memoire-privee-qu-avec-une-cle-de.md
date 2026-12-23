<!-- socle: couche=backlog zone=publique -->
# B-0517 — La CI ne lit la mémoire privée qu'avec une clé de déploiement, qui demande un ordinateur : un jeton de GitHub en second choix

> statut : abandonné · origine : J-2026-12-23-K · lu : backlog@bb711f2b · ref : D-0369

**Attend le premier usage de la mémoire privée par Alarme**, sur la réponse de Théo (D-0362).

La CI du dépôt public lit le dépôt privé de la mémoire avec une clé de déploiement, rangée
dans ses secrets : `ssh-keygen` la crée, ce qui demande un ordinateur. Théo veut garder
les deux possibilités : la clé, et un jeton de GitHub créé sur le site, qu'un téléphone
permet.

La clé reste la voie donnée par défaut : elle n'expire pas. Le jeton est le second choix.
Ne retient pas la 0.3.3 : pour Alarme, Théo prend l'ordinateur.

À vérifier avant tout code : qu'un jeton à portée fine se limite à un seul dépôt en lecture
seule, sa durée la plus longue, et ce que dit la CI quand il a expiré, qui doit nommer le
geste au lieu d'un clone impossible. Le journal de la CI est public : ni l'adresse ni le
jeton n'y paraissent.

**Sans objet depuis L-0118** (ADR-0178) : la CI ne lit plus aucun dépôt privé, le second dépôt étant retiré du
socle.

## Satisfait quand

- [ ] La CI lit la mémoire privée avec une clé de déploiement, ou avec un jeton, au choix de l'humain
- [ ] La mise en place dit les deux voies, ce que chacune demande, et que le jeton expire
- [ ] Un jeton expiré ou refusé se dit comme tel, avec le geste qui le remplace
