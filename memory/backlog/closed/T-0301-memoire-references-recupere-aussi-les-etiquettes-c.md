<!-- socle: couche=backlog zone=publique -->
# T-0301 — memoire.references récupère aussi les étiquettes cite/* de l'origine avant de refuser un commit absent

> statut : fait · origine : J-2026-12-16-B · besoin : B-0452 · lu : backlog@f9be8081 · ref : ce commit

Un commit. Sur un commit cité absent, `memoire.references` récupère, avec les têtes de pull requests (`recuperer_pull_requests`), les étiquettes `cite/*` de l'origine, selon le modèle de menace de B-0452 ; son défaut injecté et son témoin sain dans `engine/socle/selftest.py` ; une note de version.

## Fait quand

- [x] Un test, dans un clone sans les étiquettes `cite/*` de son origine, voit `memoire.references` accepter un commit que seule l'une d'elles garde, et refuser un commit que rien ne garde
