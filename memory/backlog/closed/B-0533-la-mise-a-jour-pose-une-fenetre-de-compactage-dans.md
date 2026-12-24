<!-- socle: couche=backlog zone=publique -->
# B-0533 — La mise à jour pose une fenêtre de compactage dans les réglages de Claude Code sans le dire

> statut : fait · origine : J-2026-12-24-AC · lu : backlog@022c8b3d · ref : D-0381

Vu chez turtle_survival le 8 décembre (issue 217, turtle_survival-B-0043). L'installeur ajoute aux réglages de Claude Code, un
fichier protégé, la fenêtre de compactage de chaque modèle du gabarit, et ne nomme que celles que le projet avait choisies et
qu'il garde. L'humain approuve donc un changement que rien n'annonce. Écarté ce jour-là, comme n'arrivant qu'une fois par projet
(J-2026-12-08-E@7ca4f1f1) ; la fenêtre générale et les modèles de la génération 5.6 sont venus depuis (T-0338@c7ebc585) : cela
revient à chaque modèle que le gabarit gagne.

## Satisfait quand

- [x] Une fenêtre que l'installeur pose se lit dans sa sortie, avec les modèles qu'elle vise ; une mise à jour qui n'en pose aucune n'en dit rien
