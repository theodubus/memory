<!-- socle: couche=demandes zone=publique -->
# D-0341 — Approuver les réglages de Claude Code de ce dépôt, la fenêtre de compactage d'un million étendue à la génération 5.6 et à tout modèle, et une valeur attendue d'un test

> date : 2026-12-21

## Décision demandée

Approuves-tu `.claude/settings.json` à son empreinte nouvelle, où l'installeur du socle étend la fenêtre de compactage d'un million de jetons à Claude Opus 5.6, à Sonnet 5.6 et à tout modèle non nommé, et le changement d'une valeur attendue dans le test qui lit ces réglages ?

## Contexte

**Le projet.** Ce dépôt fabrique le socle, l'outil qui donne à un projet logiciel une mémoire, des contrôles et des règles de travail pour son agent de code ; chess et turtle_survival sont les deux projets réels qui l'emploient.

**Le chantier.** Le 21 décembre, tu as demandé de corriger, avant la mise à jour de ces deux projets, le compactage automatique à un million de jetons, perdu avec la sortie de la génération 5.6. Le compactage est le résumé que Claude Code fait de la conversation quand elle atteint sa fenêtre ; trop tôt, il perd ce que la mémoire n'a pas encore reçu. Le correctif est écrit et ses tests passent ; il reste ton accord, puis la fusion.

**La question.** Le correctif change deux choses que toi seul approuves : un fichier protégé, et ce qu'un test existant attend.

Le fichier protégé, `.claude/settings.json`, règle Claude Code dans ce dépôt. Il nommait six modèles, jusqu'à la génération 5.5. L'installeur y ajoute Claude Opus 5.6 et Sonnet 5.6, chacun à un million, et une ligne générale, `autoCompactWindow` à un million, qui vaut pour les modèles que la liste ne nomme pas. Sans elle, chaque génération nouvelle redemanderait un correctif et ton approbation dans chaque projet. Les hooks ne changent pas.

Le test, `test_une_installation_neuve_pose_la_fenetre_de_chaque_modele`, dans `tests/test_installeur.py`, vérifie la liste exacte des clés que l'installeur écrit dans un projet neuf. Avant : `$schema`, `modelSettings`, `hooks`. Après : `$schema`, `autoCompactWindow`, `modelSettings`, `hooks`.

## Éléments cités

- `.claude/settings.json` sha256:0cffce96a0c63b80
- B-0487@11632b49 — le besoin que tu as demandé : une session de la génération 5.6 compacte à un million de jetons, parce que ses réglages le disent.
- T-0338@49a8bd16 — la tâche qui le corrige, et qui fera ces deux changements une fois ta réponse donnée.
- ADR-0137@f0d74588 — la décision de l'agent du 7 décembre : l'installeur pose cette fenêtre pour une liste de modèles, et garde celle qu'un projet a choisie.

## Où regarder

- Le fichier d'aujourd'hui, avant le changement : https://github.com/theodubus/memory/blob/53fb36424c1eba392a185781da4eed23364d603e/.claude/settings.json
- La tâche et ses critères : https://github.com/theodubus/memory/blob/53fb36424c1eba392a185781da4eed23364d603e/memory/backlog/T-0338-le-gabarit-des-reglages-nomme-les-modeles-de-la-ge.md

## Options

- Valider : les deux changements se font tels que décrits, et le lot se fusionne. Effort nul ; risque faible : une session longue consomme davantage avant de se résumer, comme sous la 5.5 ; réversible, en retirant les lignes.
- Refuser : rien ne change ici, et le correctif est à revoir. Effort : un nouvel aller-retour ; risque : des sessions Opus 5.6 continuent de compacter vers 380 000 jetons ; réversible.

## Conséquences

Si tu valides : l'agent termine et fusionne le lot, vérifie la fenêtre dans une session neuve, puis te dit de mettre à jour turtle_survival et chess. Si tu refuses : le lot ne se fusionne pas, et ces mises à jour attendent une autre voie. Sans réponse : le lot attend, et elles avec lui.

## Recommandation

Valider. Vérifié : la documentation d'Anthropic donne un million de jetons à Opus 5.6 et à Sonnet 5.6 ; une session Opus 5.6 de ce dépôt a compacté à 380 000 jetons, une autre avait la fenêtre entière sans réglage, donc le défaut varie ; la même clé, posée pour Opus 5.5, fixait bien la fenêtre ; les sept tests de ces réglages passent. Supposé, à mesurer après la fusion : que la clé agit de même sous la 5.6, et que la ligne générale l'emporte aussi sur le défaut de Claude Code ; sinon, elle se retire et la liste suffit.

## Réponses possibles

- `valider` — les réglages approuvés à cette empreinte, la valeur attendue du test changée, le lot fusionné.
- `refuser` — les deux restent tels quels, et le correctif se revoit.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
