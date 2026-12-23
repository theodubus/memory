# Où doit vivre la mémoire privée d'un projet

Étude de T-0376, le 23 décembre 2026, sans code. Elle compare les voies pour
le choix de Théo ; elle ne tranche pas.

## Le besoin

Alarme deviendrait public pour une seule raison : les exécutions de CI y sont
gratuites et sans plafond. Sa mémoire doit rester privée, elle ; c'est une
conséquence, pas le but. La question n'est donc pas « où ranger une mémoire
privée », mais « comment faire tourner la CI sans frais sans rien publier de
privé ».

Trois contraintes de Théo : aucun frais, sur un compte GitHub gratuit (D-0364) ;
les minutes gratuites d'un dépôt privé ne suffiront pas (D-0365) ; le code
d'Alarme peut être public, sans son historique (D-0355). Le code déjà écrit
pour la mémoire privée ne compte pas dans la comparaison.

## Ce qui est établi

Chaque fait porte sa provenance. **Lu** : la page a été ouverte. **Extrait** :
seul un moteur de recherche en a rendu des passages, la page n'étant pas
joignable d'ici. **Mesuré** : relevé dans ce dépôt.

| | Fait | Provenance |
| --- | --- | --- |
| E1 | Une session cloud à plusieurs dépôts ne charge les hooks d'aucun ; à un seul dépôt, elle les charge, tant qu'aucun autre n'est ajouté | lu, [Claude Code, réglages](https://code.claude.com/docs/en/settings) et [environnements](https://code.claude.com/docs/en/cloud-environments) |
| E2 | L'API de GitHub répond 403 à une session pour tout dépôt qui ne lui est pas attaché, même public | lu, [environnements](https://code.claude.com/docs/en/cloud-environments) |
| E3 | Un secret réseau de l'environnement ne sert pas pour GitHub ; il sert pour d'autres sites, et `gitlab.com` est joignable par défaut. Que git passe par lui n'est écrit nulle part | lu, même page |
| E4 | Une variable de l'environnement se lit par quiconque s'en sert, agent compris ; la documentation déconseille d'y mettre un secret | lu, même page |
| E5 | Rien ne dit qu'un script d'environnement puisse poser des hooks qui valent pour toutes ses sessions | lu, même page |
| E6 | Compte gratuit : 2 000 minutes par mois pour tous les dépôts privés du compte, chaque travail arrondi à la minute du dessus ; gratuit sans plafond dans un dépôt public | extrait, [GitHub, facturation](https://docs.github.com/en/billing/concepts/product-billing/github-actions) ; une page récente écrit 12 dollars, soit 2 000 minutes au tarif Linux |
| E7 | Compte gratuit : ni branche protégée, ni fusion automatique dans un dépôt privé | extrait, [règles](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) et [fusion automatique](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-auto-merge-for-pull-requests-in-your-repository) |
| E8 | La CI d'un dépôt ne doit servir qu'au projet que ce dépôt porte ; sinon GitHub peut couper la CI ou suspendre le compte | extrait, [conditions d'Actions](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features) |
| E9 | Le journal de CI d'un dépôt public se lit par tout compte GitHub ; une pull request venue d'un fork ne reçoit pas les secrets | extrait, [journaux](https://docs.github.com/actions/managing-workflow-runs/using-workflow-run-logs) et [événements](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) |
| E10 | Une clé de déploiement vaut pour un seul dépôt, en lecture ou en écriture, sans échéance. Un jeton à accès fin peut se limiter à un dépôt et au droit d'y poser un statut de commit | extrait, [clés](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys) et [jetons](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens) |
| E11 | Une machine à soi ne coûte rien aujourd'hui. GitHub a annoncé 0,002 dollar la minute dans un dépôt privé, puis l'a reporté sans date | articles d'autres sites, qui citent GitHub : pas de source primaire |
| E12 | Un travail qui attend une machine éteinte échoue au bout de 24 heures | extrait, [limites](https://docs.github.com/en/actions/reference/limits) |
| E13 | GitLab, compte gratuit : un jeton dure 365 jours au plus ; une clé de déploiement en lecture seule existe | extrait, [jetons](https://docs.gitlab.com/user/profile/personal_access_tokens/) et [clés](https://docs.gitlab.com/user/project/deploy_keys/) |
| E14 | CircleCI, gratuit : 30 000 crédits par mois, soit 3 000 minutes sur la machine Linux moyenne, deux fois moins sur la grande | extrait, [tarifs](https://circleci.com/pricing/) |
| E15 | Ce dépôt, le plus actif, a reçu 351 push du 30 novembre au 23 décembre, soit environ 460 par mois. Tous les contrôles du socle hors suite de tests y passent en moins d'une minute | mesuré, API des exécutions, et un push de mémoire seule en 44 secondes |

## Les voies

**1. Tout privé, dans les minutes gratuites.** Écartée par D-0365.

**2. Tout privé, la CI sur une machine à Théo.** Alarme reste comme il est ; ses
travaux de CI partent sur l'ordinateur de Théo, où GitHub installe un programme
qui les attend. Rien n'est jamais public.

**3. La copie publiée.** Alarme reste comme il est, privé, mémoire comprise, et
le travail y continue. À chaque push, un travail d'une minute ou deux copie le
code seul dans un dépôt public ; la CI tourne là-bas, et son résultat revient sur
le commit privé, avec le journal d'un échec.

**4. Deux dépôts, le privé sur GitLab.** Le travail passe dans un dépôt GitHub
public ; la mémoire est un second dépôt, privé, sur GitLab, que la session lit
par un secret réseau. C'est ce que D-0361 proposait.

**5. Un seul dépôt public, la mémoire chiffrée dedans.** La clé est dans
l'environnement cloud et dans les secrets de la CI.

**6. Deux dépôts GitHub, les hooks posés par l'environnement cloud.** Le script
de l'environnement écrirait les réglages que la session ne lit plus dans les
dépôts.

**7. Tout privé, la CI chez un autre service gratuit.** CircleCI, par exemple.

## La comparaison

| Critère | 2. Machine de Théo | 3. Copie publiée | 4. GitLab | 5. Chiffrée |
| --- | --- | --- | --- | --- |
| Hooks en session cloud | oui (E1) | oui (E1) | oui (E1) | oui (E1) |
| Ce qui peut fuir | rien | le contenu d'un fichier de code, et le journal de CI | le code, le journal de CI, et tout ce que l'agent écrit en travaillant : messages de commit, pull requests, commentaires | comme GitLab, plus la mémoire entière si la clé fuit |
| Une fuite se répare | sans objet | en partie : la copie se supprime et se refait sans rien perdre ; ce qui a été copié entre-temps reste | non : l'historique public est celui du travail | non |
| Théo lit la mémoire par un lien | oui, GitHub | oui, GitHub, comme aujourd'hui | oui, sur GitLab, avec un second compte | non, illisible sur GitHub |
| Gestes de Théo, une fois | installer le programme de GitHub sur son ordinateur | créer le dépôt public, une clé, un jeton | un compte et un dépôt GitLab, un jeton, un réglage, une clé | une clé à deux endroits |
| Gestes dans la durée | laisser l'ordinateur allumé quand un agent travaille | aucun, ou refaire le jeton s'il a une échéance | refaire le jeton chaque année (E13) | aucun |
| Frais | aucun aujourd'hui, un tarif annoncé puis reporté (E11) | aucun ; une à deux minutes privées par push, soit 460 à 920 par mois au rythme de ce dépôt (E6, E15) | aucun | aucun |
| Travail de l'agent à chaque lot | inchangé | inchangé | deux dépôts à commiter, pousser et fusionner ensemble | inchangé, mais des conflits illisibles entre deux branches |
| Si un côté manque | ordinateur éteint : la CI attend, puis échoue (E12) | copie absente ou minutes épuisées : le travail continue, sans CI | GitLab ou son jeton absent : plus de mémoire, donc plus de travail | clé absente : plus de mémoire |
| Branche protégée et fusion automatique | non (E7) | non (E7) | oui | oui |
| Déplacer Alarme | rien à déplacer | rien à déplacer | tout : dépôt neuf, mémoire convertie | tout |
| À écrire | presque rien : dire au workflow du socle sur quelle machine tourner | la copie, le retour du résultat, et la CI du socle coupée en deux ; un lot, peut-être deux | corriger le guide et le skill, adapter les liens ; un lot court | essayer le mode, jamais servi en session cloud |

**La 6 ne tient pas.** Rien ne dit qu'elle marche (E5) ; si elle marchait
aujourd'hui, elle pourrait cesser sans bruit, et ce sont les garde-fous qui
disparaîtraient.

**La 7 déplace le plafond sans le lever** (E14) : une fois et demie les minutes de
GitHub au mieux, moins sur une machine plus grande. Sous D-0365, elle finit au même
point, avec une CI à réécrire.

**La 5 demande ce que la documentation déconseille** : la clé, dans une variable que
tout ce qui tourne dans la session peut lire (E4). Et la mémoire chiffrée reste
publique pour toujours.

## Ce qui départage la copie et GitLab

- **Ce qui sort.** Avec la copie, une seule porte s'ouvre vers le public, une liste
  de dossiers à copier, qu'un programme applique. Avec GitLab, l'agent travaille en
  public : chaque phrase qu'il écrit est une porte, et le contrôle des fuites ne
  reconnaît que des identifiants et des mots déclarés, jamais une reformulation
  (ADR-0014).
- **Le quotidien.** Avec la copie, un projet travaille comme tous les autres. Avec
  GitLab, chaque lot tient deux dépôts à jour ensemble.
- **Revenir en arrière.** La copie s'arrête en supprimant un workflow. GitLab
  suppose d'avoir déplacé Alarme.
- **Pour GitLab** : la branche protégée et la fusion automatique, que GitHub refuse à
  un dépôt privé gratuit ; la CI lue directement ; et aucune minute privée.

Le 22 décembre, l'agent avait d'abord conseillé la copie, puis retiré ce conseil :
le travail restant privé, sa CI l'aurait été aussi (J-2026-12-22-AU). C'était mal
vu : la CI peut tourner dans la copie. D-0361 la citait, sans la recommander.

## Ce qui reste supposé

Pour la copie :

- qu'une clé de déploiement puisse pousser un fichier de workflow, ce que GitHub
  refuse à un jeton sans le droit voulu ; sinon, un jeton qui a ce droit ;
- que faire tester par la copie le code qu'elle porte respecte les conditions
  d'Actions (E8) : c'est leur lettre, le code testé étant dans le dépôt qui le
  teste. Un dépôt public vide qui testerait du code privé ne les respecterait pas ;
- le nombre de push d'Alarme, et les minutes que prennent les autres dépôts privés
  du compte : ils partagent les 2 000.

L'agent ne lit pas la CI de la copie depuis sa session (E2) : le retour du résultat
et du journal d'un échec n'est pas un confort, la voie ne marche pas sans lui.

Pour GitLab : que git passe par un secret réseau (E3), et que la CI de GitHub lise le
dépôt GitLab avec sa clé.

## Ce que devient le code de la 0.3.3

La mémoire privée dans un second dépôt marche sur un ordinateur, où rien n'éteint les
hooks ; en session cloud, avec un second dépôt GitHub, non. Le guide, le skill et
`private setup` disent aujourd'hui le contraire, et se corrigent dans tous les cas.

- **Si GitLab est retenu**, ce code sert, et la 0.3.3 sort après l'essai.
- **Sinon**, aucun projet ne s'en sert. Il est écrit et relu : il se fusionne corrigé,
  sans numéro nouveau, donc sans rien publier, et part avec la version suivante. Plus
  rien ne s'y ajoute ; une revue de cap dira s'il faut le retirer.
