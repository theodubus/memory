<!-- socle: couche=backlog zone=publique -->
# T-0250 — Spécification, modèle de menace, puis l'installeur remplace l'adaptateur principal sur une demande validée qui cite l'empreinte du fichier donné par --adapter

> statut : fait · origine : J-2026-11-30-K · besoin : B-0410 · lu : backlog@b92ae05c · ref : D-0261, ce commit

D'abord la spécification et le modèle de menace, dans une décision : la
voie suggérée par Théo, l'installeur qui remplace `.socle/adapter.toml`
quand une demande validée cite son chemin et l'empreinte du fichier
donné par `--adapter`, et ce que l'installeur dit pour la poser (le
chemin et l'empreinte à citer). Puis le code, son défaut injecté et son
témoin sain, le guide et la note de version, française et anglaise.

## Fait quand

- [x] un test remplace l'adaptateur adapté d'un projet équipé par celui de `--adapter` quand une demande validée cite son chemin et son empreinte, et le garde, en disant quoi demander, sans elle ou sur une autre empreinte
- [x] l'auto-test injecte le remplacement sans demande validée, et un témoin sain y fait passer celui qu'une demande validée approuve
