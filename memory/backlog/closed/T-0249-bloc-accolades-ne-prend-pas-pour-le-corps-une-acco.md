<!-- socle: couche=backlog zone=publique -->
# T-0249 — _bloc_accolades ne prend pas pour le corps une accolade ouverte dans les parenthèses des paramètres

> statut : fait · origine : J-2026-11-30-K · besoin : B-0409 · lu : backlog@b92ae05c · ref : D-0261, ce commit

Le correctif de `_bloc_accolades` (`engine/socle/tests_reader.py`),
reproduit d'abord par un test qui échoue ; avec sa note de version,
française et anglaise. Le corps d'un test d'appel (`test(…)`) est
lui-même dans les parenthèses de l'appel : c'est l'accolade ouverte
dans les parenthèses des paramètres qui ne compte pas, pas toute
accolade entre parenthèses.

## Fait quand

- [x] un test lit le corps entier, avec ses assertions, de `test('x', async ({ page }) => { expect(1).toBe(1) })`, sur une ligne et sur plusieurs
- [x] un test lit de même `it('x', async ({ a, b } = {}) => {`, `function f({ a }) {` et `test('x', ({ page }) => aide(page));`, un corps en expression
- [x] le cas simple `test('x', () => {` se lit comme avant
