<!-- socle: couche=backlog zone=publique -->
# B-0452 — Dans une session cloud, memoire.references refuse un commit que seule une étiquette cite/* garde : le clone ne récupère pas ces étiquettes, et le contrôle ne récupère que les têtes de pull requests

> statut : fait · origine : J-2026-12-16-A · ref : B-0175, B-0116, ce commit · lu : backlog@b7cad888

Relevé à la mise à jour de turtle_survival, le 16 décembre
(J-2026-12-16-A) : l'audit de l'installeur a échoué sur
`memoire.references`, le commit cité `935b161` n'étant gardé que par une
étiquette `cite/*` (B-0116), que le clone de la session cloud n'avait
pas récupérée. L'agent les a récupérées à la main
(`git fetch origin 'refs/tags/cite/*:refs/tags/cite/*'`), et le contrôle
a passé. Sur cet échec, l'installeur proposait `--adoption`, à tort : le
défaut n'était pas dans le projet (J-2026-12-16-B). Le constat vient du
compte rendu de l'agent ; l'atelier ne lit pas turtle_survival
(C-0011@2c259378).

`memoire.references`, sur un commit absent, récupère les têtes de pull
requests de l'origine (`recuperer_pull_requests`, B-0117, B-0175), pas
les étiquettes : un clone de session cloud, superficiel puis complété
par `git fetch --unshallow`, ne suit que les étiquettes des commits de
ses branches, et une étiquette `cite/*` garde justement un commit
qu'aucune branche n'atteint.

## Modèle de menace

Le garde-fou est `memoire.references` sur une référence `commit:`. Ce
qu'il arrête, comme avant : un commit inventé ou mal recopié, et un
commit que plus rien ne garde sur l'origine, ni branche, ni pull
request, ni étiquette. Ce qu'il laisse passer en plus : un commit que
garde une étiquette `cite/*` de l'origine, pas encore récupérée par le
clone, comme il laisse déjà passer celui d'une tête de pull request.

## Satisfait quand

- [x] Dans un clone qui n'a pas les étiquettes `cite/*` de son origine, `memoire.references` accepte un commit que seule l'une d'elles garde, et refuse toujours un commit que rien ne garde
