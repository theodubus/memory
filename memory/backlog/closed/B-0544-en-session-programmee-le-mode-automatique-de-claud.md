<!-- socle: couche=backlog zone=publique -->
# B-0544 — En session programmée, le mode automatique de Claude Code refuse encore la fusion que la politique permet à l'agent, et la session s'arrête là

> statut : fait · origine : J-2026-12-26-A · ref : B-0516@bae285fc, ADR-0166@011a5b4e, C-0036@1dd1e2aa, ce commit · lu : backlog@c6045062

Vu chez turtle_survival en 0.5.0 (issue 224, turtle_survival-B-0045), sur deux pull requests, dans deux sessions programmées : CI verte,
revue faite, la commande du guide, et l'autorisation que l'installeur pose bien en place. Claude Code refuse, motifs « Destructive or
Unwanted Actions » puis « Undermining Oversight ». C'est B-0516, fermé le 24 décembre après deux fusions passées, avec l'engagement de
le rouvrir au premier refus ; la 216 l'avait déjà montré ici.

**Établi le 26 décembre dans la documentation de Claude Code** : une session cloud ne lit pas les règles `allow` d'un dépôt ;
`autoMode.allow` ne se lit ni dans les réglages du projet, ni, en cloud, dans ceux de l'utilisateur, ce qui ferme la voie de secours
de B-0516. Mais elle lance les hooks du dépôt quand il est seul dans la session, et un « autorisé » rendu par un hook des réglages
« can skip the classifier ». C'est la voie qu'ADR-0166 gardait en réserve : elle retire une vérification de Claude Code, et se demande
donc à Théo (D-0385).

**L'essai du 26 décembre** (J-2026-12-26-H) : la 229 se fusionne du premier coup, dans la session programmée. Claude Code note que la
décision vient du hook (`source: hook`), quand ses autres commandes passent par le juge (`classifier`). Première des trois. Théo y avait
accepté un appel une demi-heure avant ; la fusion n'a pourtant pas consulté le juge, que sa présence influençait.

**Le deuxième** (J-2026-12-26-J) : la 230 se fusionne du premier coup, dans une session programmée où Théo n'a rien écrit ; l'accord vient du
hook. Reste la troisième, dans un autre dépôt passé à la 0.6.0 : elle se lit dans ses retours.

**Chez chess, le hook se tait à chaque fusion** (issue 231, chess-B-0170, J-2026-12-28-A) : sa CI saute des travaux réservés aux pull requests, et
un travail sauté compte ici pour un échec. Le juge de Claude Code a refusé deux sessions de suite. T-0419, sous D-0387. Les trois fusions de
suite se comptent après elle.

## Modèle de menace

Écrit avant le code de T-0415 ; Théo a validé la porte (D-0385). Un « autorisé » du hook remplace le juge du mode automatique : il ne se
rend que si tout ce qui suit est vrai, et le silence rend la commande à Claude Code, qui juge comme sans le hook.

Ce que la porte arrête, en gardant le silence :

- **Une autre commande glissée avec la fusion.** Un « autorisé » vaut pour tout l'appel : la commande est comparée en entier à une forme
  écrite, sans autre option, substitution, redirection ni séparateur. Un appel qui porte un autre réglage que son texte, sa
  description et son délai (un bac à sable coupé, un ordinateur de l'humain, l'arrière-plan) n'est pas cette forme.
- **Une fusion que la politique ne permet pas, la pull request d'une autre session, un autre dépôt** : les conditions d'ADR-0126 et
  d'ADR-0198, déjà jugées par la même fonction.
- **Une CI pas verte.** Un contrôle en cours, en échec, annulé ou neutre ; un commit sans aucun contrôle, ou dont tous les travaux sont sautés ;
  un travail que GitHub n'a pas
  encore créé parce qu'il en attend un autre (son exécution n'est pas finie) ; un statut externe en attente ou en échec ; une réponse
  absente, illisible ou coupée.
- **Un mode où l'humain a voulu décider.** Hors du mode automatique, le hook se tait : la demande de Claude Code reste.

Ce qu'elle laisse passer : un travail sauté par une condition mal écrite, qui aurait dû tourner, si un autre a réussi (D-0387, ADR-0204) ; une
revue pas faite, et, dans ce dépôt, un hook que l'agent aurait changé, puisqu'il en écrit le code, ce que
D-0385 a dit à Théo ; une demande en attente sur le contenu, qu'elle ne disait pas, et que le guide dit. L'agent en répond seul. Le hook lit GitHub avec le `gh` de la session,
comme la fusion elle-même : un `gh` détourné tromperait les deux, ici comme avec toute règle d'autorisation. Les règles `deny` et `ask` des
réglages, que l'humain écrit, restent évaluées par Claude Code après un « autorisé » (sa documentation, lue le 26 décembre).

## Sa clôture

Fermé sous D-0391@00ef502b, sur la réponse de Théo (D-0400@73f3cd2f) : chess et turtle_survival, qui avaient signalé le refus (issues 231 et 224), ont écrit sous la 0.7.0, qui le
corrige, sans en reparler (issues 241, 246 et 249). Le critère d'avant demandait trois fusions de suite en session programmée, dans deux dépôts ; une seule se compte depuis
la 0.7.0, la 239. Il n'a donc pas été montré en entier. Une issue qui redit ce refus rouvre le besoin.

## Satisfait quand

- [x] deux projets qui avaient signalé le refus ont reçu la version corrigée, et ne l'ont pas redit
