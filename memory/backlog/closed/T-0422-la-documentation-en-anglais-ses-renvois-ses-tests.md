<!-- socle: couche=backlog zone=publique -->
# T-0422 — La documentation en anglais, ses renvois, ses tests et sa note de version, une fois les textes français validés par Théo

> statut : fait · origine : J-2026-12-28-B · besoin : B-0547 · après : T-0418 · lu : backlog@e24fd2f9 · ref : ce commit

Les textes que T-0418 a fait valider, posés : l'anglais du guide, du fonctionnement et de la référence ; les renvois du gabarit d'`AGENTS.md`
et des skills vers le guide suivis ; `socle help` donne le guide et dit où sont les deux autres.

Avec elle, comme Théo l'a accepté (D-0394) : la référence et le fonctionnement rejoignent les textes que suit le juge des phrases perdues
(`TEXTES_DE_L_AGENT`, dans `engine/socle/checks_tests.py`), avec son défaut injecté. Et une phrase du skill `socle-request` à accorder au moteur : elle dit qu'un test changé en
attendant sa demande « ne se commite qu'après la réponse », alors qu'il se commite et se pousse quand la branche par défaut exige la CI.
De même le gabarit d'`AGENTS.md`, qui dit que l'agent s'arrête « dès qu'une décision revient à l'humain » ; le skill `socle-handoff` et les textes disent
qu'il mène ce qui n'en dépend pas, puis s'arrête.

## Modèle de menace

De la règle étendue, dans ce dépôt seul (mode amont) ; Théo en a accepté le risque (D-0394).

- *Ce qu'elle arrête encore* : une valeur attendue changée sans que le texte ait quitté la phrase ; une phrase de « Politique d'autonomie » ou de « Ne
  jamais », d'un format validé (`FORMAT.md`, les gabarits des demandes, les notes de version) ou qu'imprime un module du moteur, même redite par la
  référence ; un test qui ne lit aucun de ces textes.
- *Ce qu'elle laisse passer* : une règle que Théo a décidée, ou une limite que dit le fonctionnement, affaiblie dans le texte et dans son test à la fois. Seule
  la relecture du lot la voit, et celle de Théo.
- *Hors du modèle* : un projet installé, où rien ne change.

## Fait quand

- [x] le guide, le fonctionnement et la référence existent en anglais, et les 21 tests de D-0394 y lisent la référence
- [x] un test qui ne perd qu'une phrase récrite de la référence ou du fonctionnement passe sans demande, et son défaut injecté est attrapé
- [x] un test borne la taille de la page d'accueil et du guide, pour qu'ils ne regrossissent pas d'une règle à la fois
- [x] un test tient les renvois : chaque titre cité par un gabarit existe dans le document nommé, dans les deux langues
- [x] une mise à jour rejouée pose les fichiers nouveaux dans un projet déjà équipé
- [x] la note de version dit où chaque chose est passée
