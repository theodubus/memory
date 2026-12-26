<!-- socle: couche=decisions zone=publique -->
# ADR-0197 — Le dépôt du socle marque par une référence git chaque défaut reçu, que l'état d'un projet lit pour ne plus le redemander (amende ADR-0192)

> statut : acceptée · date : 2026-12-26 · source : B-0542@1009cdf1, ADR-0192@5e8699e2, ADR-0164@11f56b39, J-2026-12-26-A@f49f86e7 · lu : decisions@b86d7437

## Contexte

ADR-0192@5e8699e2 fait clore un défaut envoyé par la parole de l'humain : une session d'un projet ne voit pas les issues d'ici. Théo ne
prévient pas toujours, l'agent redemande, et une issue est déjà partie deux fois. En session cloud, l'API de GitHub n'est ouverte
qu'aux dépôts de la session ; un dépôt public s'y lit pourtant par git, ce que l'état fait déjà pour les versions (ADR-0164@11f56b39).

## Décision

1. **La marque est une référence git de ce dépôt**, `refs/socle-defects/<projet>-B-NNNN/<numéro de l'issue>`. Hors des branches et des
   étiquettes, aucun clone ne la reçoit et aucune page ne la montre. Elle désigne un commit vide, sans parent : la poser ne pousse
   aucun fichier.
2. **Un workflow de l'atelier la pose**, `.github/workflows/received-defects.yml`, à l'ouverture et à la modification d'une issue du
   propriétaire. Il relit toutes ses issues et ne pose que les marques qui manquent : un passage manqué se rattrape au suivant. Il
   lit les titres « ## <projet>-B-NNNN — » du texte, la forme que rend `socle defects` ; jamais ce que dit l'issue.
3. **Un projet la lit** par un seul `git ls-remote`, cinq secondes au plus, et seulement s'il a un défaut à envoyer, une origine en
   ligne et un nom qui n'est pas privé. L'état et `socle defects` retirent un défaut marqué de ce qui revient à l'humain, et donnent à
   l'agent la commande qui le clôt. Sans réponse, rien ne change.
4. **La parole de l'humain clôt toujours** (`--sent`). Elle seule clôt un défaut coupé entre plusieurs liens, dont une marque ne dit pas
   que la suite est arrivée.

Écartés : lire l'API de GitHub, fermée en session cloud ; une étiquette, que tout clone recevrait et qui se mêlerait aux versions ; un
fichier publié dans le dépôt public du socle, un commit par issue dans le produit ; clore sans l'agent, l'état ne faisant que lire.

## Modèle de menace

- **Arrêté** : une issue d'un autre compte ne marque rien. Son texte, comme celui du propriétaire, ne passe jamais par le shell : seuls
  un identifiant d'une forme fixe et un numéro en sortent.
- **Ce qui passe** : une marque posée à la main par qui peut écrire ici ferait clore un défaut jamais envoyé ; un défaut renuméroté
  après son envoi est redemandé, et un autre défaut qui prendrait ensuite son numéro passerait pour reçu. Un texte complété, ou raccourci,
  après l'envoi est clos tel quel, son ajout jamais transmis. L'agent voit l'issue avant de clore.

## Conséquences

L'état d'un projet qui a un défaut ouvert fait une requête de plus. `roadmap` ne lit pas le réseau, et le dit à envoyer jusqu'à sa
clôture. La marque ne s'efface pas : quelques octets par issue. Se défait en retirant le workflow, `defects.recus` et ses deux appels.
