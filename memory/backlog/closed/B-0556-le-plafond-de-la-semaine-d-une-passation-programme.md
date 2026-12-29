<!-- socle: couche=backlog zone=publique -->
# B-0556 — Le plafond de la semaine d'une passation programmée est de 75 % sans réglage, et Théo le veut à 80 %

> statut : fait · origine : J-2026-12-29-G · lu : backlog@be10455c · ref : ce commit

Théo le tranche le 29 décembre (D-0396) : le défaut du produit passe de 75 à 80 %. Il remplace, sur ce seul point, celui qu'il avait gardé le 20 décembre
(D-0320@543a0c1f) ; les 85 % de l'atelier ne changent pas.

Un projet qui a sa ligne `week_ceiling` dans `.socle/policy.toml` la garde : l'installeur ne touche pas à ce fichier, et le défaut ne se lit que sans elle. Un
projet qui n'a que le commentaire du modèle n'a rien réglé : il passe à 80 % à sa mise à jour, son commentaire disant encore 75, ce que la note de version dit.

## Satisfait quand

- [x] sans réglage, une session programmée part tant que la semaine, son lot compris, tient sous 80 %
- [x] un projet qui a réglé son plafond garde le sien après la mise à jour
