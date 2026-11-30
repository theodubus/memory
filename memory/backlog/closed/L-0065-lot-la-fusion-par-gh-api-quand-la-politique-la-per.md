<!-- socle: couche=backlog zone=publique -->
# L-0065 — Lot — la fusion par gh api quand la politique la permet (B-0406)

> statut : fait · origine : J-2026-11-30-C · après : L-0064, T-0247 · lu : backlog@f02c51dd · ref : D-0259, ce commit · utilisation-début : 14 %, 11 % · utilisation-fin : 51 %, 16 %

Le seul lot de la pause du socle (D-0259) : B-0406, en une tâche, T-0247.
Il touche le hook de l'agent (`engine/socle/hooks.py`), sur la preuve du
30 novembre (J-2026-11-30-B : la fusion de la PR #131 refusée, CI
verte, sous une politique qui la permet), ses tests
(`tests/test_garde.py`) et l'auto-test (`engine/socle/selftest.py`), le
guide, le skill `socle-batch`, les notes de version, puis le prompt de
la mise à jour de chess. Un garde-fou change : revue sans contexte.

## Revues

### Passe 1 — 2026-11-30

Commits : 077d48c6..583c9a22
- Bloquant : le défaut injecté n'attrapait que la tête non poussée
- Bloquant : le guide, la note et le prompt promettaient toute écriture par gh api refusée
- Ouvre : rien (un paragraphe ajouté à B-0400)
