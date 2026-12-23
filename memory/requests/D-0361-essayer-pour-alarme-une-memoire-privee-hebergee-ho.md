<!-- socle: couche=demandes zone=publique -->
# D-0361 — Essayer pour Alarme une mémoire privée hébergée hors de GitHub, et retenir la version 0.3.3 jusqu'à ce que l'essai parle

> date : 2026-12-23 · retirée : Théo demande d'abord l'étude des voies

## Décision demandée

Avant de publier la 0.3.3 et de déplacer Alarme, essayer de ranger sa mémoire privée dans un dépôt GitLab plutôt que dans un second dépôt GitHub.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi, dans chacun de tes projets, dont Alarme.

**Le chantier.** Le 22 décembre, tu as choisi pour Alarme un dépôt public neuf, pour ses exécutions de CI gratuites, et un dépôt privé pour sa mémoire. Le 23, tu as confié à l'agent toute la mise en place, sauf la clé d'accès de la CI. Le code est écrit et relu : c'est la version 0.3.3, prête, pas publiée. Alarme n'a pas bougé.

**La question.** La revue de cap du 23 décembre a trouvé que la voie prévue ne marche pas dans tes sessions cloud. Le guide dit d'attacher le dépôt privé à chaque session. Or une session cloud qui a deux dépôts ne charge plus les hooks d'aucun : la documentation de Claude Code l'écrit, et trois incidents l'avaient montré en octobre.

Les hooks sont les programmes du socle que Claude Code lance seul : au démarrage pour donner l'état du projet, avant chaque commande pour refuser les dangereuses, en fin de tour pour vérifier. Sans eux, l'agent d'Alarme n'aurait plus son état, et chaque commit lui serait refusé. Si le dépôt privé n'est pas attaché, la session n'a sans doute pas le droit de le lire.

Un dépôt privé hébergé ailleurs que sur GitHub contourne le problème. La session garde un seul dépôt, celui d'Alarme, donc ses hooks. Elle lit et écrit l'autre avec un jeton que tu ranges dans les réglages de ton environnement cloud, et que l'agent ne voit pas.

## Éléments cités

- D-0355@8029a756 — ton choix du 22 décembre : un dépôt public pour le code d'Alarme, un privé pour sa mémoire
- D-0360@c1b6a2b8 — ta réponse du 23 décembre : l'agent met tout en place, sauf la clé d'accès
- B-0513@53208a4a — le besoin encore ouvert : une session cloud neuve retrouve la mémoire privée sans geste de ta part

## Où regarder

- [La documentation de Claude Code](https://code.claude.com/docs/en/settings#settings-in-cloud-sessions), « Settings in cloud sessions » : avec plusieurs dépôts, une session ne lit pas leurs hooks.
- [Le guide du socle](https://github.com/theodubus/memory/blob/e03b6dd33ad27f1f9a22f0c4f8b68513a025eeed/engine/socle/HELP.md), « Mettre en place la mémoire privée » : le conseil à corriger, « attachez ce dépôt à chaque session ».

## Options

- **GitLab** (recommandée). Tes deux dépôts restent, le privé est sur GitLab. Effort pour toi : un compte gratuit, un dépôt vide, un jeton et un réglage, puis le jeton à refaire chaque année. Risque : jamais essayé ; tu lirais la mémoire sur GitLab, et les liens que donne l'agent seraient à adapter. Réversible : le dépôt se déplace.
- **`chiffre`** : un seul dépôt, public, où la mémoire est chiffrée. Le socle sait déjà le faire, sans l'avoir essayé en session cloud. Effort : une clé à ranger dans ton environnement cloud. Risque : la mémoire est illisible sur GitHub, même pour toi, et son texte chiffré reste public pour toujours. Peu réversible.
- **`tout-prive`** : Alarme reste dans son dépôt privé, et un automatisme copie son code dans un dépôt public où tourne la CI. Effort : du code à écrire, un lot au moins. Risque : la CI ne parle qu'après la copie. Réversible.

## Conséquences

- **Si tu valides** : l'agent te donne les gestes un par un, puis une session d'Alarme essaie de lire et d'écrire le dépôt GitLab. Si ça marche, il corrige le guide, publie la 0.3.3, et Alarme se déplace. Sinon, il revient vers toi avec les deux autres voies.
- **Si tu refuses** : pas d'essai. La 0.3.3 sort avec un guide qui dit que la mémoire privée ne marche pas en session cloud, et Alarme reste comme aujourd'hui.
- **Sans réponse** : rien ne sort et Alarme ne bouge pas. Aucun autre projet n'attend la 0.3.3.

## Recommandation

Valider : c'est la seule voie qui garde ton choix du 22 décembre, et l'essai coûte peu.

Vérifié, dans les documentations : les hooks absents à plusieurs dépôts ; un jeton rangé dans l'environnement sert pour d'autres sites que GitHub, jamais pour GitHub ; gitlab.com est joignable par défaut ; un jeton GitLab peut pousser, et dure un an au plus.

Supposé : que git passe bien par ce jeton dans une vraie session, et que la CI de GitHub lise un dépôt GitLab avec la même clé d'accès. L'essai le dira.

## Réponses possibles

- `valider` — essayer GitLab ; la 0.3.3 attend le résultat
- `chiffre` — un seul dépôt public, la mémoire chiffrée dedans
- `tout-prive` — Alarme reste privé, son code copié dans un dépôt public pour la CI
- `refuser` — pas d'essai ; la 0.3.3 sort avec un guide corrigé, Alarme reste comme aujourd'hui
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
