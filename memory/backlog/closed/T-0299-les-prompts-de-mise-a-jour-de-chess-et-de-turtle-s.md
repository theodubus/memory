<!-- socle: couche=backlog zone=publique -->
# T-0299 — Les prompts de mise à jour de chess et de turtle_survival réduits à quelques lignes qui renvoient au skill socle-update

> statut : fait · origine : J-2026-12-15-T · après : T-0298 · ref : ADR-0143, ce commit · besoin : B-0450 · lu : backlog@b7cad888

Un commit, après T-0298. `docs/fabrication/chess/prompt-mise-a-jour.md`
et son pendant de turtle_survival : le prompt se réduit à cloner le
socle, lire et suivre le gabarit du skill dans le clone, puis le
supplément de l'atelier : ne pas fusionner, ce qui est propre au pilote
(pour chess, proposer de lever la consigne qu'il tenait en attendant le
socle), et la forme du compte rendu. Leur partie « Ce qui change »
disparaît : l'installeur imprime les notes, et l'historique du fichier
garde l'ancien texte.

## Fait quand

- [x] Le prompt de chess et celui de turtle_survival renvoient au skill du clone, gardent le supplément de l'atelier et ne redisent aucune note de version
