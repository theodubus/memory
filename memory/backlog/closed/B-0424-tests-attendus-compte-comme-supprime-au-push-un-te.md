<!-- socle: couche=backlog zone=publique -->
# B-0424 — tests.attendus compte comme supprimé, au push, un test que la branche ajoute puis retire, absent de la branche par défaut

> statut : abandonné · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : D-0278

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
valeur attendue sans validation humaine. ADR-0104 (B-0043, B-0167) juge
à dessein la plage qui part depuis le commit distant : une valeur
attendue poussée sur la branche, absente de la branche par défaut, ne
s'affaiblit plus sans validation, parce que la CI l'a vue ; c'est le cas
d'un agent qui écrit un test honnête, le pousse, puis l'affaiblit pour
le faire passer. Ses deux tests (`tests/test_branche_disparue.py`) le
vérifient sur une valeur affaiblie.

Laisser passer la suppression d'un test absent du point de départ, comme
le demande ce besoin, défait cette protection pour tout test que la
branche a ajouté : supprimer le test puis le réécrire plus faible sous un
autre nom passe, la suppression étant libre et le nouveau test sans
valeur antérieure. Exempter la suppression seule ne la garde donc pas.
Le choix entre garder la protection et la lever revient à Théo
(J-2026-12-07-S) ; la lever change les deux tests d'ADR-0104.

## Satisfait quand

- [ ] Un test que la branche ajoute puis retire, absent de la branche par défaut, ne fait pas refuser le push
- [ ] Un test présent sur la branche par défaut que la plage supprime reste refusé sans validation
