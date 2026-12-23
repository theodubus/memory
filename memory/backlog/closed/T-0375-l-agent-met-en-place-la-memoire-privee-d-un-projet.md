<!-- socle: couche=backlog zone=publique -->
# T-0375 — L'agent met en place la mémoire privée d'un projet, sauf la clé d'accès

> statut : fait · origine : J-2026-12-23-N · besoin : B-0515 · lu : backlog@30630287 · ref : ce commit

La spécification de B-0515, point 4 (D-0360@c1b6a2b8). `engine/socle/private_setup.py`,
l'option `--private-layers` de l'installeur, le skill `socle-private-memory` et le guide.
`test_le_hook_la_refuse_a_l_agent` reste vrai : `socle private install`, qui crée la clé,
reste à l'humain.

## Fait quand

- [x] Un test : l'agent met en place le dépôt privé par `socle private setup`, qui ne crée aucune clé et donne à l'humain les gestes de la sienne
- [x] Un test : l'installeur écrit les couches privées dans la politique d'un projet installé, neuf ou non
- [x] Le skill dit la mise en place entière, de la demande à la clé
