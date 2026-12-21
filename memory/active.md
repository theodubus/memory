<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

La pull request 191 (L-0101 et T-0340), à fusionner sur sa CI verte. Puis,
en priorité, L-0103 (T-0341) : un retour bloquant de chess, le
`#[cfg(test)]` d'un champ que `tests.regression` prend pour un module de
tests ; deux pull requests de chess en sont arrêtées.

## Prochaines étapes

1. L-0103, livré dès qu'il est prêt.
2. Finir L-0102 : D-0344 est validée ; `git apply` du correctif gardé dans
   `docs/fabrication/passation-L-0102/`, le dossier retiré, T-0339, B-0489
   et L-0102 clos. Dans la même pull request que L-0103 s'il ne le retarde
   pas.
3. Puis dire à Théo de mettre à jour chess, bloqué, d'abord, et
   turtle_survival (B-0486). `MOTEUR_DE_CHESS` avance ensuite, et leurs
   comptes rendus se trient dans JA-0006.
