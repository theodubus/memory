<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0091 (J-2026-12-20-V, J-2026-12-20-W, J-2026-12-20-X) : T-0321 et
T-0323 sont fusionnées (#177, ADR-0150). T-0322 est codée et close
(349f1bce, J-2026-12-20-AA, ADR-0151), et corrigée sur la capture de
Théo : ▶ et ✓ comptent pour deux (0fbbc5f9, J-2026-12-20-AB, ADR-0152).
La politique à 85 % de Théo (D-0327) est dans la branche de l'agent.
La passe 2 de sa revue, sur tout le lot, est chez un relecteur.

Théo, relayé par la session d'avant (J-2026-12-20-AD) : sur son
téléphone, un bloc marqué `diff` défile, pas un bloc marqué `text`.
B-0477 lui pose la question d'intention : le bloc de la feuille de
route marqué `diff`, sans coupure, les besoins à 3 espaces, ou la
coupure à 34 gardée.

## Prochaines étapes

1. Les constats du relecteur traités ; L-0091 clos avec `--usage`
   (départ : 76 % @ 2026-12-20T08:10:00Z, 88 % @ 2026-12-20T20:00:00Z),
   la pull request ouverte, fusionnée sur sa CI verte, la distribution
   vérifiée, la feuille de route redonnée.
2. La réponse de Théo à B-0477 consignée en séance ; s'il choisit le
   bloc marqué `diff`, chaque test dont la valeur attendue change lui
   est nommé, avant le code, dans le lot suivant.
3. Le lot suivant : T-0316 sur D-0315, B-0472 et B-0476 à juger
   satisfaits, B-0477.
4. Au backlog, s'il passe le tri : la garde de la passation ne lit
   pas un commit de fusion.
5. B-0466, sur D-0323 : sa spécification d'abord.
