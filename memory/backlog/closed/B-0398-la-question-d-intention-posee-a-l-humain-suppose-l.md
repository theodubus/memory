<!-- socle: couche=backlog zone=publique -->
# B-0398 — La question d'intention posée à l'humain suppose le code et le raisonnement de l'agent, et lui laisse des choix de voie réversibles

> statut : fait · origine : J-2026-11-29-T · ref : D-0255, B-0387, J-2026-11-29-E, ce commit · lu : backlog@dfc70941

Le point 3 de la revue de cap 14 (J-2026-11-29-S), retenu par Théo
(D-0255). En sept jours, Théo a écrit cinq fois ne pas comprendre une
question qu'on lui posait (J-2026-11-23-I, J-2026-11-24-J,
J-2026-11-25-P, J-2026-11-27-T, J-2026-11-29-E). La question d'intention
de B-0387 lui demandait un choix de voie que l'agent a ensuite pris
seul, réversible et mesurable (politique, point 3), après qu'elle l'avait
sorti de son lot. Le skill `socle-request` du produit demande à cette
question « le besoin tel que l'agent le comprend, le choix qui reste, sa
recommandation », sans dire qu'elle doit se comprendre sans le code ni
le raisonnement de l'agent ; « Pour toi » seul porte cette exigence.

## Satisfait quand

- [x] le skill `socle-request` du produit dit que la question d'intention ne demande que l'intention du besoin et dit ce qui se passe aujourd'hui, en mots qui ne supposent ni le code ni le raisonnement de l'agent
- [x] il dit qu'un choix de voie réversible et mesurable revient à l'agent, en ADR, et ne se pose pas à l'humain
