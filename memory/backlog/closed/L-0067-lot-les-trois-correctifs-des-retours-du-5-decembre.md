<!-- socle: couche=backlog zone=publique -->
# L-0067 — Lot — les trois correctifs des retours du 5 décembre, déjà vérifiés

> statut : fait · origine : J-2026-12-05-A · après : L-0066, T-0252, T-0253, T-0254 · lu : backlog@c68c35ac · utilisation-début : 66 %, 61 % · ref : ce commit · utilisation-fin : 80 %, 63 %

Les trois retours du 5 décembre (D-0263) que leur vérification dans le
code a reproduits par un test rouge, corrigés dans la même séance : le
sujet binaire d'une décision de séance dans le dossier de revue
(`engine/socle/review.py`, retour 1 de turtle_survival), les lignes en
`#` d'un message donné que prepare-commit-msg déplaçait, et la feuille
de route exigée après une clôture défaite (`engine/socle/hooks.py`,
retours 8 et 16 de chess). Chacun une correction de quelques lignes et
son test ; aucune valeur attendue ne change.

## Revues

### Passe 1 — 2026-12-05

Commits : b05e8488..5f0bb18a

Relecteur sans contexte (Opus 5.5, 141 000 jetons) : les trois critères
tenus, aucun bloquant. Écartés, par but-et-tri : un sujet texte dont git
normalise les fins de ligne (`eol=crlf`, `core.autocrlf`) se dirait
changé, configuration qu'aucun projet n'a ; un texte non UTF-8 se dit
« binaire », sans rien perdre ; un amendement sans éditeur d'un commit
humain finissant par des lignes en `#`, comportement d'avant, pas un
usage d'agent.

- Bloquant : aucun
- Ouvre : rien
