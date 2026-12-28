<!-- socle: couche=demandes zone=publique -->
# D-0387 — Laisser le hook du socle compter un contrôle sauté comme passé, quand il autorise l'agent à fusionner sa propre pull request

> date : 2026-12-28

## Décision demandée

Compter un contrôle sauté comme passé, quand le hook du socle vérifie la CI avant d'autoriser l'agent à fusionner sa propre pull request.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi, dans chacun de tes projets de code (chess, turtle_survival, JustCook, Alarme et ce dépôt).

**Le chantier.** L'agent doit pouvoir avancer sans toi, fusion comprise, là où ta politique le permet. Le 26 décembre, tu as accepté que le hook, un contrôle écrit dans le dépôt, autorise lui-même cette fusion à la place du juge de Claude Code, qui la refusait parfois. Une condition était que GitHub dise tous les contrôles du commit « finis et réussis ». La version 0.6.0 l'apporte, et les deux premières fusions ici sont passées sans toi.

**La question.** Chez chess, cela n'a jamais marché : deux sessions de suite se sont arrêtées sur un refus de Claude Code, et tu as dû autoriser la fusion à la main. Le hook s'était tu, parce que la CI de chess contient des contrôles sautés.

Un contrôle sauté est un travail de la CI que GitHub n'a pas lancé, parce qu'une condition écrite dans le projet l'écarte. La CI de chess se lance deux fois, au push et pour la pull request, et certains travaux sont réservés à l'une des deux : l'autre les note « sautés ». Il y en a donc sur chaque commit, et le hook, qui exige « réussi » partout, ne donne jamais son accord.

La règle proposée : un contrôle sauté ne retient plus l'accord, à condition qu'au moins un autre ait réussi. Un contrôle en échec, annulé ou en cours le retient toujours. Quand un travail est sauté parce qu'un autre a échoué, cet échec suffit à tout arrêter. GitHub suit la même règle pour ses propres contrôles exigés.

L'issue proposait de compter aussi comme passés les contrôles « neutres », ceux qui ne disent ni oui ni non. Je ne le retiens pas : la revue de code de Claude Code conclut ainsi même quand elle a trouvé des défauts.

Deux corrections viennent avec, sans rien autoriser de plus : le hook acceptera les deux champs de la commande dans l'ordre inverse, et dira à l'agent pourquoi il s'est tu.

## Éléments cités

- T-0419@056c24d3 — la tâche qui fera ce changement, avec ses tests
- D-0385@8e38c577 — ta validation du 26 décembre, dont celle-ci change une condition

Les deux tests dont une valeur attendue change, dans `tests/test_garde.py` :

- `test_controles_reussis_exige_tous_les_controles_finis_et_reussis` : le cas « un travail sauté » passe de « le hook se tait » à « le hook autorise ». Dans tous les autres cas, il n'autorise toujours pas, mais dit pourquoi au lieu de ne rien rendre.
- `test_la_fusion_autorisee_rend_aussi_les_liens_gardes` : dans son dernier cas, une CI sans aucun contrôle, cette raison s'ajoute au texte rendu.

## Où regarder

- [L'issue de chess](https://github.com/theodubus/memory/issues/231) : ce que chess a vu, et la forme de sa CI.
- [Ce que le hook exige aujourd'hui de la CI](https://github.com/theodubus/memory/blob/65bf63ac888540a3b1b8cc09a28153d663fd8289/engine/socle/state.py#L82-L112) : « réussi » partout, sauté exclu.

## Options

- **Valider** (recommandée). Effort : un lot court. Risque : si une condition mal écrite saute un travail qui aurait dû tourner, le hook ne le verra pas, et le juge de Claude Code ne sera plus consulté non plus. Réversible : une ligne à remettre, ou la fusion rendue à l'humain dans la politique du projet.
- **Refuser.** Effort nul, aucun risque nouveau. Sur chess et tout projet dont la CI saute un travail, la fusion dépend toujours du juge de Claude Code, et peut s'arrêter jusqu'à ton retour.

## Conséquences

- **Si tu valides** : l'agent écrit le code et ses tests, les fait relire, et chess le reçoit à sa prochaine mise à jour. Claude Code peut te demander d'accepter l'écriture de ce code, comme le 26 décembre.
- **Si tu refuses** : l'ordre des deux champs se corrige quand même, et la raison du silence ne s'écrit que dans la trace locale du hook, sans changer de test.
- **Sans réponse** : rien ne change, chess peut encore s'arrêter sur une fusion.

## Recommandation

Valider, parce que la règle actuelle rend ta décision du 26 décembre sans effet sur chess, et que celle de GitHub est la même.

Vérifié : la cause, dans le code et dans un test qui l'affirme ; la règle de GitHub et le verdict neutre de la revue de Claude Code, dans leurs documentations.

Supposé : que ce soit la seule raison du silence chez chess, dont l'agent d'ici ne lit pas la CI. L'issue le dit.

## Réponses possibles

- `valider` — un contrôle sauté ne retient plus l'accord du hook, si au moins un autre a réussi ; les deux tests nommés changent
- `refuser` — un contrôle sauté retient toujours l'accord ; aucun des deux tests ne change
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
