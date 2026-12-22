<!-- socle: couche=backlog zone=publique -->
# B-0508 — La CI du socle tourne deux fois à chaque push d'une pull request, et les exécutions s'empilent

> statut : ouvert · origine : J-2026-12-22-AL · lu : backlog@19e780c6

Vu chez Alarme à sa mise à jour du 22 décembre
(`docs/fabrication/alarme/mise-a-jour-2026-12-22.md`) : le workflow du socle se
lance pour le push et pour la pull request, auto-test compris, 4 minutes
chacun. Trois push rapprochés y ont empilé leurs exécutions, et la fusion les
attend.

À trancher avant le code : annuler l'exécution qu'un push plus récent rend
inutile (`concurrency`), jamais sur la branche par défaut ; et ne plus lancer
deux fois l'auto-test pour un même commit. La fusion par l'agent attend la CI
de son commit de tête, et une protection de branche exige le travail par son
nom : ni l'une ni l'autre ne doit prendre une exécution annulée pour un échec,
ou attendre une exécution qui ne vient pas.

## Satisfait quand

- [ ] Un push sur la branche d'une pull request ouverte ne joue l'auto-test qu'une fois, et un push plus récent n'attend pas les exécutions du précédent
