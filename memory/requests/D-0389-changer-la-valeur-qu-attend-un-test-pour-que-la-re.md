<!-- socle: couche=demandes zone=publique -->
# D-0389 — Changer la valeur qu'attend un test, pour que la revue de cap revienne bien tous les cinq lots, même quand des lots sont ouverts au moment où elle se tient

> date : 2026-12-28

## Décision demandée

Changer la valeur qu'attend un test, pour que la revue de cap compte aussi les lots qui étaient ouverts quand la précédente s'est tenue.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi, dans chacun de tes projets de code (chess, turtle_survival, JustCook, Alarme et ce dépôt).

**Le chantier.** Le lot en cours corrige ce que chess et turtle_survival ont signalé le 28 décembre. S'y ajoute un défaut vu ici le même jour, en tenant la revue de cap : c'est la relecture où un agent neuf juge si l'effort va vers le but du projet. Le 16 décembre, tu l'as voulue tous les cinq lots, un lot étant un ensemble de tâches livrées ensemble.

**La question.** Aujourd'hui, elle peut venir deux lots trop tard, ou plus. Chaque revue note au journal le numéro du plus haut lot, qu'il soit fini ou non, et la suivante ne compte que les lots d'un numéro supérieur. Un lot ouvert pendant la revue et fini après n'est donc jamais compté.

La correction : la revue note le dernier lot fini, et à côté ceux d'un numéro plus petit qui sont encore ouverts. Tous comptent alors une fois finis, et ceux que la revue a déjà vus ne se recomptent pas.

Un test affirme le comportement d'aujourd'hui. L'agent ne change jamais seul ce qu'un test attend, d'où cette demande.

Le test, dans `tests/test_revue_de_cap.py` : `test_la_valeur_a_ecrire_est_le_plus_haut_lot_ouvert_ou_clos`. Avec les lots 1 et 2 finis et le lot 3 ouvert, il attend le lot 3 ; il attendrait le lot 2, le dernier fini. Son nom suivrait : il dirait « le dernier lot clos ». Le reste du test, le cas sans aucun lot, ne change pas.

## Éléments cités

- T-0424@724991e9 — la tâche qui fera ce changement, avec ses propres tests
- B-0551@b1200d82 — le défaut : la revue de cap vient jusqu'à deux lots trop tard
- C-0039@0ef785d3 — ta consigne du 16 décembre : une revue de cap tous les cinq lots, et à la fin d'un jalon

## Où regarder

- [Le test aujourd'hui](https://github.com/theodubus/memory/blob/d3c0fbd7/tests/test_revue_de_cap.py#L74-L76) : sa première ligne, dont la valeur attendue passerait du lot 3 au lot 2.

## Options

- **Valider** (recommandée). Effort : une petite tâche. Risque : faible, un mauvais compte avancerait ou reculerait une relecture, sans toucher au code des projets. Réversible : une fonction à remettre.
- **Refuser.** Effort nul. Risque : la revue continue de venir en retard dès que des lots sont ouverts quand elle se tient. Réversible : la question peut se reposer.

## Conséquences

- **Si tu valides** : l'agent fait la correction dans un prochain lot, et tes projets la reçoivent à leur mise à jour suivante.
- **Si tu refuses** : rien ne change dans le moteur ; ici, l'agent continue de noter à la main le dernier lot fini, comme il l'a fait le 28 décembre.
- **Sans réponse** : comme un refus, et le reste du lot se livre sans attendre.

## Recommandation

Valider, parce que ta consigne dit tous les cinq lots, et que le test affirme aujourd'hui un rythme plus lent.

Vérifié : la cause, dans le code et dans ce test ; le journal, qui note deux autres revues tenues avec un lot ouvert.

Supposé : qu'aucun projet ne compte sur l'ancienne valeur. Aucun ne l'a signalé.

## Réponses possibles

- `valider` — la revue note le dernier lot fini, et le test attend cette valeur
- `refuser` — la revue note toujours le plus haut lot, ouvert ou non ; le test ne change pas
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
