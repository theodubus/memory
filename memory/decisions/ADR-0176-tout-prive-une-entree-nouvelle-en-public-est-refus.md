<!-- socle: couche=decisions zone=publique -->
# ADR-0176 — Tout privé, une entrée nouvelle en public est refusée ; la mise en place prend son accord dans la conversation, avant de rien changer

> statut : remplacée · date : 2026-12-23 · source : J-2026-12-23-Q@d3a9b9ae, B-0515@78bd9dec, D-0360@c1b6a2b8 · lu : decisions@b7bbd286 · remplacée-par : ADR-0178

## Contexte

La revue du lot (J-2026-12-23-Q@d3a9b9ae) a montré deux choses. Tout privé, `socle
decision` écrivait en public la question et les mots exacts de l'humain, `socle approve`
et `socle init` de même, et rien ne le refusait. Et la mise en place que disait le skill
s'arrêtait à sa deuxième étape : le mode compagnon choisi, `prive.verrou` refuse tout
commit jusqu'à `private setup`, celui de la demande compris.

## Décision

1. **Une seule règle dit où s'écrit une entrée nouvelle** (`zone_d_ecriture`) : la couche
   selon la politique, `--private` ou `--public` à la main. `socle new`, `decision`,
   `approve` et `init` la suivent.
2. **`prive.couches` refuse une entrée nouvelle en public quand les six couches sont
   privées**, sauf la demande qui nomme `socle private convert`, que la conversion exige
   en public (ADR-0173@2117918e). Avec quelques couches privées seulement, il ne juge
   rien : `--public` y est un choix, et rien dans l'arbre ne le distingue d'un oubli.
3. **Ce qui est déjà poussé ne se retire plus** (D-0356@35c1faea) : ce qui se bascule est
   refusé, `socle private move` en sort ; une demande ou une consigne, que rien ne sait
   retirer d'une branche poussée, est dite sans rien bloquer. En CI, tout est poussé.
4. **Un dépôt sans commit** se juge au commit seul, d'un bloc : la mémoire qu'il reprend
   se convertit avant. La fin de tour ne l'attend pas, l'humain n'ayant pas encore dit oui.
5. **L'accord de la mise en place se prend dans la conversation, avant de rien changer**,
   puis tout se fait d'un trait : aucun tour ne finit sur une politique sans dépôt. La
   décision se consigne après `private setup`, et `--protected` y écrit les fichiers
   protégés qu'elle couvre. La demande dont parle ADR-0175@89b5b1fe, point 5, est celle-là.

Écartés : laisser commiter une demande avant la mise en place, ce qui assouplit
`prive.verrou` ; basculer une demande répondue, un format de plus pour un cas que le
commit refuse déjà ; un avertissement là où ni l'un ni l'autre ne vaut.

Modèle de menace : un agent honnête qui écrit au mauvais endroit, ou suit une commande qui
s'y trompe. Un `--no-verify` qui publie une demande passe la CI avec un avertissement : la
refuser n'y rendrait rien privé (ADR-0098@3081a5ed).

## Conséquences

L'humain approuve le mode et les couches en mots, sans avoir vu l'empreinte de la
politique, que le moteur ajoute à sa décision. Se défait en retirant le contrôle, son
défaut injecté et son témoin ; la règle de la zone, en rendant `_consigner` au public.
