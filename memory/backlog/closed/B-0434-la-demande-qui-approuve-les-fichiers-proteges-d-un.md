<!-- socle: couche=backlog zone=publique -->
# B-0434 — La demande qui approuve les fichiers protégés d'une mise à jour se remplit à la main, une ligne par fichier, et l'étape de l'installeur qui la dit mêle trois cas en un paragraphe

> statut : fait · origine : J-2026-12-08-E · lu : backlog@b26337bc · ref : ce commit

Les retours 1 et 5 de chess du 8 décembre (J-2026-12-08-E). Sa mise à
jour a changé 38 fichiers protégés ; leur demande d'approbation cite
chacun, son chemin et son empreinte, une ligne par fichier, que l'agent
a extraites par `grep` et `sed` : une ligne oubliée ou mal recopiée ne
se voit qu'au contrôle. Ainsi à chaque mise à jour en session cloud, où
l'humain n'a pas de terminal pour `socle approve` : le cas des deux
pilotes.

Vérifié : `socle new request` ne pré-remplit pas « Éléments cités » ;
`protege.fichiers` (`engine/socle/checks_ratchet.py`) ne donne chaque
chemin et son empreinte qu'au milieu d'une phrase (« une demande
validée doit citer `<chemin>` et `sha256:…` »). L'étape de « Et
maintenant » qui le dit en session cloud (`et_maintenant`,
`engine/socle/installer.py`) tient en un paragraphe d'environ
1 500 caractères, qui mêle la session cloud ordinaire, la session qui a
dû ajouter le dépôt du socle et la branche par défaut sans CI du socle
exigée : le cas qui s'applique se trouve à la relecture.

## Satisfait quand

- [x] Une commande du socle donne, dans la forme que la demande cite, une ligne par fichier protégé changé, son chemin et son empreinte, que la demande d'approbation d'une mise à jour reprend sans recopie à la main
- [x] L'étape de l'installeur qui dit comment approuver les fichiers protégés en session cloud nomme cette commande, et sépare ses cas, un par sous-point, ou ne dit que celui qu'elle détecte
