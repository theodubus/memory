<!-- socle: couche=backlog zone=publique -->
# T-0321 — Le récap qui donne à l'humain une branche à supprimer la donne avec le lien de la page des branches du dépôt, que l'état imprime déjà

> statut : fait · origine : J-2026-12-20-S · besoin : B-0472 · ref : D-0322@f91c0eee, C-0041@f39ac7aa, ce commit · lu : backlog@ae694a60

Un commit, sur D-0322@f91c0eee : l'état imprime déjà la page des
branches sous chaque branche à supprimer (B-0112) ; le lien se perd
entre l'état et le récap de l'agent. Le lot choisit, par une ADR, entre
la règle des liens de la section du socle d'`AGENTS.md`, qui ne nomme
pas les branches et n'a plus que 603 octets de marge, et le contrôle
des liens de la fin de tour, qui avertirait d'un récap qui donne une
branche à supprimer sans ce lien. Une note de version.

## Fait quand

- [x] Un test : un projet installé dit à son agent, ou le contrôle de la fin de tour lui rappelle, de donner une branche à supprimer avec le lien de la page des branches du dépôt
