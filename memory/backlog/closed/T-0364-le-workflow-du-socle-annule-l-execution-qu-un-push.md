<!-- socle: couche=backlog zone=publique -->
# T-0364 — Le workflow du socle annule l'exécution qu'un push plus récent rend inutile, jamais sur la branche par défaut

> statut : fait · origine : J-2026-12-22-AS · besoin : B-0508 · lu : backlog@d61984f4 · ref : ce commit

Les points 4 et 5 de la spécification de B-0508, dans le gabarit
`engine/socle/templates/socle.yml`, sa traduction et le workflow de l'atelier.
Lire d'abord la documentation de GitHub sur `concurrency` : ce que devient une
exécution en attente quand `cancel-in-progress` est faux.

## Fait quand

- [x] Un test : les deux gabarits et `python-versions.yml` groupent par workflow et par référence, et donnent son propre groupe à chaque commit de la branche par défaut
- [x] Vu ici, sur une pull request : un second push annule les exécutions du premier, et l'agent fusionne sur la CI du dernier
