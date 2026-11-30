<!-- socle: couche=backlog zone=publique -->
# B-0409 — Le lecteur de tests prend la déstructuration des paramètres d'un test JavaScript, celle des fixtures de Playwright, pour le début de son corps

> statut : fait · origine : J-2026-11-30-K · lu : backlog@b92ae05c · ref : D-0261, ce commit · priorité : haute

Relevé dans turtle_survival, que Théo fait corriger pendant la pause
(D-0261) : `_bloc_accolades` (`engine/socle/tests_reader.py`, mode
`block = "braces"` de l'adaptateur javascript) fait commencer le corps
d'un test à la première accolade ouverte de sa ligne. Pour
`test('…', async ({ page }) => {`, c'est celle de `{ page }`, la
déstructuration des fixtures que Playwright exige : le corps lu se
réduit à ` page }) => {`, et `tests.creux` refuse le test comme « sans
assertion », alors qu'il en contient. Une accolade ouverte dans les
parenthèses des paramètres n'est pas le corps.

## Satisfait quand

- [x] Un test JavaScript dont les paramètres déstructurent un objet, comme ceux de Playwright, se lit avec son corps entier, et ses assertions y sont vues
