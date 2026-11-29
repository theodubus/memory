<!-- socle: couche=backlog zone=publique -->
# T-0236 — prepare-commit-msg juge le commit d'agent que le hook avant commit n'a pas jugé

> statut : fait · origine : J-2026-11-29-H · besoin : B-0387 · ref : ADR-0121, ce commit · lu : backlog@8e87c317

Les points 1 à 3 d'ADR-0121, dans `engine/socle/hooks.py` : le hook
avant commit note la tête et l'arbre qu'il a jugés ; prepare-commit-msg,
sur un commit d'agent que la note ne désigne pas, rend le jugement du
hook avant commit, puis celui de commit-msg sauf pour `git merge`. Le
refus se trace sous l'étage `git-prepare-commit-msg`. Le défaut injecté
et son témoin sain dans `engine/socle/selftest.py`.

## Fait quand

- [x] un test montre, sur un vrai dépôt aux hooks posés, un commit d'agent de `git revert`, puis de `git cherry-pick`, refusé par prepare-commit-msg sur un contrôle rapide en échec, puis accepté une fois le défaut retiré
- [x] un test montre un second commit de `git revert` ou `git cherry-pick` dans la même commande refusé, comme un second `git commit`
- [x] un test montre une fuite de la mémoire privée dans le message d'un `git revert` d'agent refusée
- [x] un test montre un `git commit` d'agent jugé une seule fois : prepare-commit-msg ne relance pas les contrôles que le hook avant commit a passés
- [x] un test montre un commit de l'humain (`git revert` hors d'une session d'agent) inchangé
- [x] l'auto-test injecte le défaut (un revert d'agent qui porte un défaut que le hook avant commit refuserait) et son témoin sain
