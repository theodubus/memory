<!-- socle: couche=decisions zone=publique -->
# ADR-0134 — verify --fast juge aussi, sur l'arbre, la plage que le hook avant push jugera, depuis la branche homonyme d'origin ; ni le hook avant commit ni la fin de tour

> statut : acceptée · date : 2026-12-07 · source : B-0407@e0a4f54a, T-0263@9d51bef1, ADR-0104@9064a311, D-0071@9b06b40c · lu : decisions@e9148265

## Contexte

Le hook avant push juge, en plus du dernier commit contre la base de
travail, la plage qui part, du commit distant au commit local, à l'étage
de la CI qui laisse partir ce que l'étage git laisse passer (`avant_push`,
D-0071) ; une branche distante disparue sans fusion, depuis le dernier
commit que ce clone y a poussé (ADR-0104). `verify --fast` ne jugeait
que l'arbre contre la base de travail : chez chess et dans l'atelier, le
30 novembre, des refus de `memoire.lectures`, `memoire.ajout-seul` et
`docs.correspondance` sur la plage ne se voyaient qu'au push, après le
commit (B-0407). Le besoin laissait à trancher où juger aussi cette plage
et ce que le second jugement coûte.

## Décision

1. `verify --fast` juge aussi la plage que le push enverrait pour la
   branche extraite vers son homonyme d'`origin` : la même fonction que
   le hook avant push (`plage_poussee`), sur la ligne que git lui
   donnerait (`push_de_la_branche`), avec ses contrôles à base, à son
   étage, et dédoublonnée comme lui. Elle va jusqu'à l'arbre de travail,
   et non jusqu'au commit local, pour que le refus se voie avant le
   commit qui le porterait.
2. Rien de plus quand le commit distant est la base de travail, que la
   vérification juge déjà, ni hors de toute branche. Une branche absente
   d'`origin` se juge comme au push : depuis le dernier commit que ce
   clone y a poussé, s'il en reste un (ADR-0104), sinon pas du tout.
3. Ni le hook avant commit ni la fin de tour ne jugent cette plage : le
   premier ne juge que l'index, la seconde le travail du tour ; c'est
   `verify --fast`, que l'agent lance avant de conclure, qui prédit le
   push.

## Conséquences

Mesuré sur ce dépôt : la passe coûte 6 secondes, pour une vérification
rapide de 3 min 38 s. Sur l'arbre, l'étage de la CI juge aussi
`docs.correspondance` et `tests.code-teste`, que l'étage git ne lance
pas : un code changé sans sa doc, ou une fonction sans test, se voit à
`verify --fast` quand la branche est poussée, comme la fin de tour le
voit déjà, une dispense à venir dans le message du commit n'étant pas
connue. La vérification complète n'est pas changée. Défaire : retirer
la passe de `cmd_verify` (`engine/socle/cli.py`) ; `plage_poussee`
garde son paramètre `arbre`.
