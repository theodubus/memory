<!-- socle: couche=backlog zone=publique -->
# B-0392 — La feuille de route que l'agent donne à l'humain est un résumé de sa main, illisible et non pilotable, au lieu de la sortie de socle roadmap

> statut : fait · origine : J-2026-11-28-E · ref : D-0246, B-0364, D-0214, ce commit · priorité : haute · lu : backlog@0cf60489

Le constat 8 du relevé d'après de chess
(`docs/fabrication/chess/cout-et-frictions-2026-11-28.md`), écarté à tort
le 28 novembre (J-2026-11-28-D) et rouvert par Théo (D-0246). Chess
disait que la feuille de route repliée à 48 colonnes pousse l'agent à la
résumer. Théo montre ce que l'agent de chess lui a donné par défaut : les
étapes réduites à leurs comptes et à leurs identifiants, plusieurs sur
une ligne, les besoins par leurs seuls numéros, « Pour toi : B-0077 ».
« Illisible et non pilotable » : il a fallu qu'il la réclame pour
recevoir la vraie sortie, celle du format qu'il a validé (D-0214).

Vérifié ici : le socle ne produit jamais cette forme courte ; c'est une
réécriture de l'agent, contre la section installée d'AGENTS.md et le
skill `socle-batch`, qui disent de coller la sortie. La consigne écrite
n'a pas suffi : rien ne refuse un message qui recopie les étapes à sa
façon.

## Satisfait quand

- [x] quand l'humain demande la suite, ou qu'un lot se clôt, il reçoit la sortie de `socle roadmap` telle quelle, sans avoir à la réclamer
- [x] un dernier message qui donne les étapes de la feuille de route sous une autre forme que sa sortie est refusé à la fin du tour, et un test le montre
