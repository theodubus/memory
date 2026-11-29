<!-- socle: couche=backlog zone=publique -->
# T-0242 — Les dépôts modèles des tests coupent la maintenance automatique de git avant d'être copiés

> statut : ouvert · origine : J-2026-11-29-T · besoin : B-0399 · lu : backlog@dfc70941

Les dépôts modèles que les tests de l'atelier copient sont créés avec
`gc.auto` à 0 et `maintenance.auto` à `false`, comme l'auto-test du
socle, avant leur premier commit ; un commit `fix:` qui le fait.

## Fait quand

- [ ] chaque dépôt modèle copié par un test coupe la maintenance automatique de git avant son premier commit, et un test le vérifie
