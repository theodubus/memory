<!-- socle: couche=demandes zone=publique -->
# D-0327 — Approuver le plafond de la semaine à 85 % que Théo a écrit dans la politique de l'atelier (pull request 178)

> date : 2026-12-20

## Décision demandée

Approuver le changement de `.socle/policy.toml` que Théo a fait lui-même dans la pull request 178 : les deux lignes `[handoff]` et `week_ceiling = 85`, à l'empreinte nouvelle citée plus bas.

## Contexte

**Le projet.** Ce dépôt fabrique le socle, un ensemble de règles, de contrôles et de hooks qui encadre le travail d'un agent de code dans un projet ; Théo s'en sert ici et dans ses projets pilotes, comme chess.

**Le chantier.** Le 20 décembre, Théo a décidé de garder à 75 % le plafond de la semaine par défaut du produit, mais de le passer à 85 % dans l'atelier, ce dépôt : une session programmée y part tant que l'usage de la semaine, plus le coût estimé de son lot, reste sous 85 %. Seul l'humain écrit la politique, que le hook de l'agent lui refuse ; Théo l'a donc écrite lui-même, sur GitHub, dans la pull request 178.

**La question.** La CI de la pull request 178 échoue sur un seul contrôle, `protege.fichiers` : un fichier protégé a changé sans qu'aucune trace de validation humaine ne soit dans le dépôt. Sans terminal, la voie prévue est cette demande, qui cite le fichier et son empreinte nouvelle ; validée, elle couvre le changement.

Le détail : la politique (`.socle/policy.toml`) est un fichier protégé, comme les hooks et la CI ; un commit qui le change doit porter une validation humaine, soit par `python3 .socle/socle approve` lancé par l'humain dans un terminal, soit par une demande qu'il valide dans la conversation. Le contrôle compare le fichier à son empreinte, un condensé SHA-256 de son contenu : la validation ne couvre que cette version exacte.

## Éléments cités

- `.socle/policy.toml` sha256:aaface1b3058de45
- D-0320@543a0c1f — la décision de Théo du 20 décembre : 75 % par défaut dans le produit, 85 % dans l'atelier.
- T-0319@395b7cbc — la tâche pour l'humain qui écrit ces deux lignes dans la politique de l'atelier.
- B-0474@d2949790 — le besoin : le plafond de la semaine faisait attendre une session programmée jusqu'à la remise à zéro.
- La pull request 178, de la branche `theodubus-patch-1`, au commit 7b9aa5cfc7ef2ca60b6907750640598612e39666 : le changement de Théo, trois lignes ajoutées à la fin de la politique.

## Où regarder

https://github.com/theodubus/memory/pull/178/files : vérifier que le seul changement est l'ajout, à la fin de `.socle/policy.toml`, d'une ligne vide puis de `[handoff]` et de `week_ceiling = 85`.

## Options

- **Valider cette demande** : l'agent fusionne la branche de la pull request 178 dans la sienne, avec cette demande et sa réponse ; sa pull request porte les deux, sa CI passe, et sa fusion fait tenir la 178 pour fusionnée par GitHub. Effort : aucun pour Théo. Risque : faible, le contenu est celui qu'il a écrit. Réversible : un commit qui retire les deux lignes, validé de même.
- **Approuver dans un terminal** : Théo lance `python3 .socle/socle approve --text "plafond de la semaine à 85 % (D-0320)"` sur sa branche, commite et pousse ; la CI de la 178 repasse. Effort : un terminal et un clone. Risque et réversibilité : les mêmes.

## Conséquences

Si Théo valide : le changement est couvert, et la session programmée qui part à 21 h 05 (heure de Paris) le livre avec la fin du lot en cours ; T-0319 se clôt avec lui. S'il refuse : la pull request 178 reste rouge, et la politique garde le plafond par défaut de 75 %. Sans réponse : de même, et les sessions programmées attendent la remise à zéro de la semaine au-delà de 75 %.

## Recommandation

Valider. Vérifié : le seul contrôle en échec sur la pull request 178 est `protege.fichiers` (journal de la CI, travail « Socle — verify, contrôles, auto-test ») ; l'empreinte citée est celle du fichier de la branche `theodubus-patch-1`, recalculée ici ; le changement est le geste exact de T-0319. Supposé : la fusion de la branche de Théo dans celle de l'agent passe le contrôle une fois la demande validée, comme la voie du guide le prévoit.

## Réponses possibles

- `valider` — la demande couvre le changement ; l'agent porte la branche de la pull request 178 dans la sienne, qui la livre.
- `refuser` — rien n'est approuvé ; la pull request 178 reste rouge.
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
