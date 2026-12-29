<!-- socle: couche=backlog zone=publique -->
# T-0431 — Importer .socle/ruleset.json sur GitHub dans un projet, et dire si GitHub l'accepte

> statut : ouvert · origine : J-2026-12-29-I · besoin : B-0557 · pour : humain · lu : backlog@6966a367

Personne n'a encore importé ce fichier : son format suit la documentation de GitHub, sans essai (ADR-0205). Théo équipe ses projets en ce moment : le prochain, installé
ou mis à jour en 0.7.2, sert d'essai. Sur GitHub, télécharger `.socle/ruleset.json` du projet, puis, dans ses réglages, « Rulesets », « New ruleset », « Import a
ruleset », « Create », et cocher « Automatically delete head branches » dans les réglages généraux.

## Fait quand

- [ ] GitHub a créé l'ensemble de règles depuis ce fichier, ou dit pourquoi il le refuse, et Théo l'a rapporté
- [ ] l'état du projet dit ensuite la CI exigée, le push forcé et la suppression refusés
