<!-- socle: couche=backlog zone=publique -->
# T-0273 — Le gabarit d'AGENTS.md, en français et en anglais, remplace la phrase de la passation reprise qui y continue par un renvoi aux étapes de la garde

> statut : fait · origine : J-2026-12-07-U · besoin : B-0400 · lu : backlog@0778d979 · après : B-0428 · ref : J-2026-12-07-AE

La voie de D-0280 : dans `engine/socle/templates/AGENTS.md` et
`AGENTS.en.md`, la phrase « partie d'une passation que sa garde accepte,
elle y continue, et cette pull request devient la sienne » (et sa
version anglaise), qui contredit la garde sur la branche d'une autre
session, devient un renvoi aux étapes de la garde, que la section dit
déjà suivre à la reprise. Après B-0428, dont l'exemption couvre le test
qui fige la phrase (`tests/test_skills.py`) ; sinon, une demande pour
ce test.

## Fait quand

- [x] Un test : la section du socle, en français et en anglais, ne dit plus qu'une passation reprise continue la pull request de la session d'avant, et renvoie aux étapes de la garde
