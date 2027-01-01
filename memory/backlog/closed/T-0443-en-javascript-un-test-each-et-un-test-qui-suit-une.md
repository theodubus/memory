<!-- socle: couche=backlog zone=publique -->
# T-0443 — En JavaScript, un test.each et un test qui suit une expression régulière à guillemet se lisent comme les autres tests

> statut : fait · origine : J-2027-01-01-F · besoin : B-0567 · lu : backlog@67bdf743 · ref : J-2027-01-01-H

`engine/socle/adapters/javascript.toml` : le motif `function` attend la description juste après `test(` ou `test.<mot>(` ; sous `test.each(…)("…", …)`, elle suit une table, sur une ligne ou
plusieurs, ou un gabarit entre accents graves. `marker_line` la voit, `function` non. Pour `/"/g`, la piste est le motif `strings`, qui ouvre une chaîne au guillemet de l'expression régulière : à
confirmer avant de corriger. Les cas du tableau de B-0567 font les tests, avec leurs témoins. Regarder aussi `test.skip.each` et `describe.each`, sans élargir au-delà de ce qui se lit mal.

## Fait quand

- [x] un test par ligne JavaScript du tableau de B-0567, chacun échouant sur le commit parent, le témoin passant des deux côtés
- [x] un défaut injecté dans `engine/socle/selftest.py`, et son témoin sain
- [x] sur un projet qui a déjà de tels tests, un commit qui ne les touche pas passe sans refus ni avertissement
- [x] la note de version, en français et en anglais
