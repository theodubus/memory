<!-- socle: couche=backlog zone=publique -->
# T-0341 — Un #[cfg(test)] ne couvre que l'item qu'il marque, et n'ouvre une zone de tests que devant un item à accolades

> statut : fait · origine : J-2026-12-21-AX · priorité : haute · besoin : B-0490 · lu : backlog@73a2e636 · ref : ce commit

Un commit dans `zones_de_test` : devant `mod` ou un autre item à
accolades (`fn`, `impl`…), la zone va jusqu'à la fin de son bloc, comme
aujourd'hui ; devant un champ, une instruction, un `use` ou un
`mod tests;`, elle ne couvre que l'item marqué. D'autres attributs et des
commentaires peuvent séparer le `#[cfg(test)]` de son item. Regarder les
trois appels de `zones_de_test` dans `checks_tests.py`, et les autres
adaptateurs à `test_module`. La note de version, française et anglaise.
Un correctif : son test échoue sur le commit parent.

## Fait quand

- [x] Un test : un `#[cfg(test)]` sur un champ, puis sur une instruction, avant un bloc `impl`, ne couvre que sa ligne ; un module de tests reste couvert en entier
- [x] Un test de `tests.regression` : le cas de chess, un appel ajouté dans un `impl` qui suit un champ marqué, n'est pas greffé sur le parent, et le correctif passe
