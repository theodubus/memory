<!-- socle: couche=backlog zone=publique -->
# B-0424 — tests.attendus compte comme supprimé, au push, un test que la branche ajoute puis retire, absent de la branche par défaut

> statut : ouvert · origine : J-2026-12-05-A · lu : backlog@c68c35ac

Le retour 11 de chess (J-2026-12-05-A), vu le 30 novembre et pour le
sondage Syzygy (une demande à l'humain de chess pour une
suppression nette nulle). Un candidat qui ajoute des tests, poussé seul
pour avoir sa CI, puis sa révocation : le hook avant push juge la plage
qui part (`plage_poussee`, `engine/socle/hooks.py`), dont la base est le
commit distant ; `tests.attendus` y lit les tests du candidat supprimés,
refusés sans validation, alors que contre la branche par défaut aucun
test ne disparaît. `Contexte.depart`, l'ancêtre commun avec elle,
existe mais ne sert pas à ce calcul. Pousser les deux ensemble prive le
candidat de sa CI.

Un garde-fou s'assouplit : son modèle de menace s'écrit avant sa tâche.

## Satisfait quand

- [ ] Un test que la branche ajoute puis retire, absent de la branche par défaut, ne fait pas refuser le push
- [ ] Un test présent sur la branche par défaut que la plage supprime reste refusé sans validation
