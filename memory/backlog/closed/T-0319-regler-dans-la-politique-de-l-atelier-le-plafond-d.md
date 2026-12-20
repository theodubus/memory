<!-- socle: couche=backlog zone=publique -->
# T-0319 — Régler, dans la politique de l'atelier, le plafond de la semaine d'une session programmée à 85 %

> statut : fait · origine : J-2026-12-20-N · besoin : B-0474 · pour : humain · ref : D-0320, ce commit · lu : backlog@21450dd1

Théo, mot pour mot : « Garder 75% defaut produit mais passer à 85%
l'atelier » (D-0320). Le défaut du produit ne change pas ; seul
l'humain écrit la politique, que le hook refuse à l'agent. Le geste :
ajouter à la fin de `.socle/policy.toml` de ce dépôt, qui ne règle pas
encore la passation, les deux lignes

```toml
[handoff]
week_ceiling = 85
```

puis commiter et pousser sur `main`, ou sur la branche de la pull
request en cours. Ce qu'il produit : `socle handoff write --scheduled`
ne fait plus attendre la remise à zéro de la semaine tant que la
semaine, plus le coût estimé du lot, reste sous 85 %.

## Fait quand

- [x] `.socle/policy.toml` règle `[handoff] week_ceiling = 85`, et une passation programmée à une semaine sous 85 % n'attend plus sa remise à zéro
