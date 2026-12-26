<!-- socle: couche=backlog zone=publique -->
# B-0544 — En session programmée, le mode automatique de Claude Code refuse encore la fusion que la politique permet à l'agent, et la session s'arrête là

> statut : ouvert · origine : J-2026-12-26-A · ref : B-0516@bae285fc, ADR-0166@011a5b4e, C-0036@1dd1e2aa · lu : backlog@c6045062

Vu chez turtle_survival en 0.5.0 (issue 224, turtle_survival-B-0045), sur deux pull requests, dans deux sessions programmées : CI verte,
revue faite, la commande du guide, et l'autorisation que l'installeur pose bien en place. Claude Code refuse, motifs « Destructive or
Unwanted Actions » puis « Undermining Oversight ». C'est B-0516, fermé le 24 décembre après deux fusions passées, avec l'engagement de
le rouvrir au premier refus ; la 216 l'avait déjà montré ici.

**Établi le 26 décembre dans la documentation de Claude Code** : une session cloud ne lit pas les règles `allow` d'un dépôt ;
`autoMode.allow` ne se lit ni dans les réglages du projet, ni, en cloud, dans ceux de l'utilisateur, ce qui ferme la voie de secours
de B-0516. Mais elle lance les hooks du dépôt quand il est seul dans la session, et un « autorisé » rendu par un hook des réglages
« can skip the classifier ». C'est la voie qu'ADR-0166 gardait en réserve : elle retire une vérification de Claude Code, et se demande
donc à Théo (D-0385).

## Modèle de menace

Écrit avec T-0415, si Théo valide.

## Satisfait quand

- [ ] Une session programmée fusionne sa pull request vérifiée sans rien demander à l'humain, trois fois de suite, dans deux dépôts
