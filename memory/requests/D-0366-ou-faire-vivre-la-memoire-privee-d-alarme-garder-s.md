<!-- socle: couche=demandes zone=publique -->
# D-0366 — Où faire vivre la mémoire privée d'Alarme : garder son dépôt privé, et publier une copie de son code où tourne la CI

> date : 2026-12-23

## Décision demandée

Laisser Alarme dans son dépôt privé, mémoire comprise, et faire tourner sa CI gratuitement dans une copie publique de son code, mise à jour à chaque push.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi, dans chacun de tes projets, dont Alarme.

**Le chantier.** Le 22 décembre, tu as choisi pour Alarme un dépôt public neuf, pour sa CI gratuite et sans plafond, et un second dépôt, privé, pour sa mémoire. Le code qu'il fallait est écrit : c'est la version 0.3.3 du socle, prête, pas publiée. Alarme n'a pas bougé.

**La question.** Cette voie ne marche pas dans tes sessions cloud : à deux dépôts GitHub, une session perd ses hooks, les garde-fous que Claude Code lance seul. L'agent proposait de ranger la mémoire sur GitLab. Tu as demandé si l'idée de départ restait la meilleure. Voici le résultat de l'étude, sans frais et sans compter sur les minutes gratuites du privé, comme tu l'as dit.

**Ce que serait la copie.** Tu travailles sur Alarme comme aujourd'hui. À chaque push, un petit travail automatique copie le code seul, sans mémoire, sans historique et sans message de commit, dans un dépôt public. La CI y tourne, et son résultat revient sur la pull request privée.

**Pourquoi pas plus tôt.** Le 22 décembre, l'agent avait écarté la copie en croyant que la CI resterait dans le dépôt privé. C'était une erreur : elle peut tourner dans la copie.

## Éléments cités

- D-0355@8029a756 — ton choix du 22 décembre : un dépôt public pour le code d'Alarme, un privé pour sa mémoire ; valider celle-ci le remplace
- D-0361@3eb65bdb — la demande sur GitLab, retirée quand tu as voulu l'étude d'abord ; celle-ci la remplace
- D-0364@f7c6e573 — ta contrainte : aucun frais, sur un compte gratuit
- D-0365@65a7bdd9 — ce que tu as dit aujourd'hui : les minutes gratuites du privé ne suffiront pas

## Où regarder

- [L'étude](https://github.com/theodubus/memory/blob/65082e46b774226ac9904bde0b133040cf8b6410/docs/fabrication/memoire-privee-voies.md) : le tableau « La comparaison » met les voies côte à côte ; « Ce qui reste supposé » dit ce qui n'est pas vérifié.

## Options

- **La copie publique** (recommandée). Effort pour toi, une fois : créer un dépôt public vide, une clé et un jeton, l'agent te guidant. Risque : un fichier privé rangé par erreur dans un dossier de code partirait en public. Chaque push prend une ou deux minutes privées, sur les 2 000 par mois que se partagent tes dépôts privés ; une fois épuisées, la CI s'arrête jusqu'au mois suivant, pas le travail. Réversible : on supprime la copie, Alarme n'a pas bougé.
- **`machine`** : tout reste privé, et la CI tourne sur ton ordinateur. Effort pour toi : y installer un programme de GitHub, et le laisser allumé quand un agent travaille, même la nuit. Risque : éteint, la CI attend puis échoue ; et le code de l'agent s'exécute chez toi. GitHub a annoncé un tarif pour cet usage, puis l'a reporté. Réversible, et presque rien à écrire.
- **`gitlab`** : le travail passe dans un dépôt public, la mémoire dans un dépôt GitLab. Effort pour toi : un compte GitLab, une clé, un jeton à refaire chaque année. Risque : chaque message de commit et chaque pull request de l'agent est public, et une fuite ne se rattrape pas ; l'agent tient deux dépôts à jour à chaque lot. En échange, GitHub y permet la fusion automatique, qu'il refuse à un dépôt privé gratuit. Peu réversible : Alarme déménage.

## Conséquences

- **Si tu valides** : l'agent écrit la copie et le retour du résultat, en un lot ou deux, te donne tes gestes un par un, puis Alarme l'essaie. Le code de la 0.3.3 entre dans la branche principale avec son guide corrigé, sans qu'une version soit publiée ; aucun projet ne s'en servant, plus rien ne s'y ajoute.
- **Si tu refuses** : Alarme reste comme aujourd'hui, avec sa CI dans les minutes privées. Le code de la 0.3.3 entre de même, sans publication.
- **Sans réponse** : rien ne se fusionne ici, et Alarme ne bouge pas.

## Recommandation

Valider : hors `machine`, c'est la voie qui expose le moins, et Alarme n'a pas à déménager. Si ton ordinateur reste toujours allumé, `machine` est plus simple et ne publie rien.

Vérifié, dans les documentations : les hooks absents à deux dépôts ; la CI gratuite d'un dépôt public ; les 2 000 minutes partagées. Mesuré : environ 460 push par mois dans ce dépôt-ci, donc 460 à 920 minutes à ce rythme.

Supposé : que GitHub laisse une clé pousser les fichiers de la CI (sinon, un jeton) ; qu'il admette cet usage, ses conditions voulant que la CI d'un dépôt serve au code qu'il porte, ce qui serait le cas ; et le rythme d'Alarme, que l'agent ne connaît pas.

## Réponses possibles

- `valider` — Alarme reste privé, une copie publique de son code porte la CI
- `machine` — Alarme reste privé, sa CI tourne sur ton ordinateur
- `gitlab` — le travail passe en public, la mémoire sur GitLab
- `refuser` — rien de tout cela ; Alarme reste comme aujourd'hui
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
