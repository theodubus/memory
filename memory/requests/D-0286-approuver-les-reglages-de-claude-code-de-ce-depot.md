<!-- socle: couche=demandes zone=publique -->
# D-0286 — Approuver les réglages de Claude Code de ce dépôt à leur empreinte nouvelle, la fenêtre de compactage de six modèles posée par l'installeur

> date : 2026-12-07

## Décision demandée

Approuves-tu `.claude/settings.json` à son empreinte nouvelle, où l'installeur du socle a ajouté la fenêtre de compactage automatique d'un million de jetons pour cinq modèles de plus que Claude Opus 5.5, hooks inchangés ?

## Contexte

**Le projet.** Ce dépôt fabrique le socle, l'outil qui donne à un projet logiciel une mémoire, des contrôles et des règles de travail pour son agent de code ; chess et turtle_survival sont les deux projets réels qui l'emploient.

**Le chantier.** Le lot en cours livre le jalon de la mise à jour de chess et de turtle_survival. Le 7 décembre, tu as posé dans les réglages de Claude Code de ce dépôt la clé `modelSettings."claude-opus-5-5".autoCompactWindow = 1000000`, et tu l'as approuvée le même jour ; la session neuve de ce soir le confirme : sa limite de contexte est d'un million de jetons, contre 400 000 sans la clé. L'installeur pose désormais lui-même cette fenêtre dans les réglages de chaque projet, pour six modèles.

**La question.** L'installeur, relancé ici comme après chaque changement du produit, a écrit les six modèles dans les réglages de ce dépôt. Ce fichier est protégé : le contrôle des fichiers protégés refuse sa version nouvelle tant qu'une décision validée ne cite pas son empreinte, et toi seul l'approuves.

Ce qui change dans le fichier : sous `modelSettings`, la clé de Claude Opus 5.5 garde sa valeur, et s'ajoutent Claude Fable 5.2, Opus 5, Sonnet 5.5, Sonnet 5 et Haiku 5.5, chacun avec `autoCompactWindow` à 1 000 000 ; l'installeur écrit le fichier dans sa forme à lui, une clé par ligne. Les hooks ne changent pas. Le compactage automatique est le résumé que Claude Code fait de la conversation quand elle atteint sa fenêtre : au milieu d'un lot, il perd ce que la mémoire n'a pas encore reçu.

## Éléments cités

- .claude/settings.json sha256:9fdc7b985c7f9a2b
- ADR-0137@f0d74588 — la décision de l'agent : la liste des modèles dans le gabarit des réglages, la fenêtre choisie par un projet gardée, le fichier écrit seulement à contenu changé.
- D-0283@d4d75f11 — ta décision du 7 décembre, qui approuvait la clé de Claude Opus 5.5 dans ce même fichier.

## Où regarder

- Le gabarit que l'installeur applique, et sa liste de modèles, en tête du fichier : https://github.com/theodubus/memory/blob/de977591d4b802b81f2a8e29ea3cc971cf44a58d/engine/socle/templates/settings.json
- La décision de l'agent sur ce choix : https://github.com/theodubus/memory/blob/de977591d4b802b81f2a8e29ea3cc971cf44a58d/memory/decisions/ADR-0137-la-fenetre-de-compactage-que-pose-l-installeur-les.md
- Le fichier lui-même, dans la pull request de la session, dont le lien suit dans la conversation : vérifier que seul `modelSettings` change.

## Options

- Valider : le fichier se commite à cette empreinte, la pull request du lot se fusionne avec lui. Effort nul ; risque faible, un modèle inconnu de Claude Code étant ignoré ; réversible, en retirant les lignes.
- Refuser : tu remets le fichier à sa version commitée, ou tu retires toi-même les modèles que tu ne veux pas ; chaque relance de l'installeur les reposera, puisque le gabarit les nomme. Effort : une modification de ta main à chaque fois.

## Conséquences

Si tu valides : le contrôle des fichiers protégés passe, la CI du lot aussi, et la pull request se fusionne. Si tu refuses : la pull request ne se fusionne pas avec ce fichier, et le gabarit est à revoir avant la mise à jour de chess. Sans réponse : la CI reste rouge sur ce fichier, et la pull request attend.

## Recommandation

Valider. Vérifié : la clé de Claude Opus 5.5 a porté la limite de contexte de cette session à un million de jetons ; les tests de l'installeur montrent les six modèles posés, les autres réglages gardés et le fichier inchangé à contenu égal. Supposé : que les cinq autres modèles suivent la même clé, faute de session qui les emploie ici.

## Réponses possibles

- `valider` — le fichier approuvé à cette empreinte, commité et fusionné avec le lot.
- `refuser` — le fichier reste à sa version commitée, et le gabarit se revoit.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
