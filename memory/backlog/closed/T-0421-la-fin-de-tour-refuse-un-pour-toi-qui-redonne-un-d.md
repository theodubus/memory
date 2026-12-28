<!-- socle: couche=backlog zone=publique -->
# T-0421 — La fin de tour refuse un « Pour toi » qui redonne un défaut déjà reçu, et la reprise relance l'état une fois placée

> statut : fait · origine : J-2026-12-28-B · besoin : B-0549 · lu : backlog@e24fd2f9 · ref : ce commit

Deux gestes : la fin de tour juge les identifiants de « Pour toi : » contre les défauts reçus, par la fonction de l'état ; la garde ajoute
« relancer `socle state` » à ses étapes, après le placement. Sans réponse du dépôt du socle dans le délai, la fin de tour laisse passer.

## Où regarder (lu le 28 décembre)

- La fin de tour : `exiger_recap` (`engine/socle/hooks.py`), à côté de `liens.branches_absentes`, son modèle : ses raisons, sa trace, son
  message à la relance, et l'annonce de `REFUS` dans l'auto-test. « Pour toi : » se lit par `human.pour_toi`.
- Juger les seuls défauts encore ouverts que « Pour toi : » cite (`defects.a_envoyer`), puis `defects.recus`, qui rend vide sans réponse : le
  réseau ne se lit que si un défaut est cité. Le lien d'une issue porte aussi l'identifiant (`chess-B-0170`) : le motif le prend.
- L'étape de la garde : une section de plus dans `engine/socle/templates/handoff-steps.md` et sa traduction, que `etapes`
  (`engine/socle/handoff.py`) choisit quand la tête locale est un ancêtre strict de la référence. Elle va juste après le placement ; une
  étape ajoutée passe les tests qui comptent les clés (D-0384), mais `test_la_tete_locale_en_retard_lit_d_abord_ce_qui_change` et ceux qui
  appellent `assertEtapes` attendent la liste entière : vérifier d'abord lesquels changeraient, et le demander s'il y en a.

**Fait (ADR-0201)**, la consigne de la garde écrite dans l'étape du premier commit, sous sa condition, et non dans une étape de plus : celle-ci
aurait changé ce qu'attendent dix tests de `tests/test_passation.py`, comptés en l'essayant sur une copie.

## Fait quand

- [x] un test rejoue le message de chess : refusé une fois, le défaut reçu nommé avec son issue ; un défaut pas encore reçu passe
- [x] son défaut injecté et son témoin sain sont dans `engine/socle/selftest.py`
- [x] un test lit la consigne de la garde, dans les deux langues, sous sa condition : la tête n'est plus celle du démarrage
