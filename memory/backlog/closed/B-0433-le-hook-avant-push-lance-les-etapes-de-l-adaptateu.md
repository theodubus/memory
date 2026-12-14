<!-- socle: couche=backlog zone=publique -->
# B-0433 — Le hook avant push lance les étapes de l'adaptateur quand la plage qui part ne change que la mémoire : des minutes à chaque push de mémoire seule

> statut : fait · origine : J-2026-12-08-E · priorité : haute · lu : backlog@b26337bc · ref : ce commit

Le retour 3 de chess du 8 décembre (J-2026-12-08-E) : sa mise à jour a
poussé quatre fois, dont trois plages de mémoire seule, et le hook avant
push a lancé chaque fois les étapes rapides de l'adaptateur, `cargo test`,
environ 2 min 30 : sept minutes sans rien que la compilation ou les tests
puissent juger. Vu aussi dans l'atelier le 8 décembre : le push du seul
retrait de la passation (`ec889263`) a coûté 291,9 s d'étapes
(`verify.tests`). Chaque reprise pousse d'abord ce retrait, une plage de
mémoire seule.

Vérifié : `git_pre_push` (`engine/socle/hooks.py`) appelle
`verification.etapes_rapides`, qui ne les saute que si le contenu de
l'arbre hors de la mémoire est celui de leur dernier passage réussi
(B-0086, `engine/socle/verification.py`). Ce repère est local : il
manque dans une session neuve, et tombe dès qu'un fichier hors de la
mémoire change dans l'arbre, même sans partir (chez chess, son fichier
de retours sous `.socle/`, puis les fichiers protégés de la mise à jour
laissés dans l'arbre jusqu'à la réponse).

## Modèle de menace

Les étapes de l'adaptateur jugent le code et les tests. Une plage dont
chaque commit ne change que des fichiers de la mémoire, que les étapes
ne lisent pas (B-0086), laisse partir le code que la branche distante,
ou, pour une branche neuve, la base et les autres branches de
l'origine, portent déjà : jugé à son propre push,
et par la CI, qui refait tout avant la fusion. Un commit qui change à la
fois la mémoire et un autre fichier ne fait pas une plage de mémoire
seule. Ce que l'arbre a sans le commiter ne part pas : les étapes ne le
jugeaient qu'en plus de ce qui part. Les contrôles du socle se jugent
comme avant sur la plage. Rien ne s'assouplit pour un agent qui
chercherait à passer : la CI de la pull request reste exigée.

## Satisfait quand

- [x] Un push dont la plage qui part ne change que des fichiers de la mémoire ne lance pas les étapes de l'adaptateur, et le dit ; les contrôles du socle s'y jugent comme avant
- [x] Un push dont la plage change un fichier hors de la mémoire lance les étapes comme avant
