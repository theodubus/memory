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

## Modèle de menace

`tests.attendus` arrête la suppression d'un test et le changement d'une
valeur attendue sans validation humaine. Il laissera passer, dans la
plage jugée, un test absent du point de départ de la branche
(`Contexte.depart`, l'ancêtre commun avec la branche par défaut) : la
branche l'a ajouté, il n'est pas encore une valeur attendue du projet,
et la CI de la pull request, qui juge depuis la branche par défaut, ne
le voit déjà pas. Le cas ne change que là où la base de la plage n'est
pas le point de départ : le hook avant push et la CI d'un push. Ce que
le point de départ contient reste exigé, test et assertion ; sans point
de départ lisible, rien ne change. Le risque laissé : un agent qui
ajoute un test, le pousse, puis l'affaiblit ou le retire avant la
fusion ; le projet n'y perd rien qu'il avait, et la revue du lot lit le
diff contre la branche par défaut.

## Satisfait quand

- [ ] Un test que la branche ajoute puis retire, absent de la branche par défaut, ne fait pas refuser le push
- [ ] Un test présent sur la branche par défaut que la plage supprime reste refusé sans validation
