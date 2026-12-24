# La mise à jour de chess du 24 décembre 2026

Théo a collé ce compte rendu dans la conversation de l'atelier
(J-2026-12-24-I). Le texte est celui de chess, tel quel, dans un bloc : ses
chemins et ses identifiants sont ceux de chess. Son tri reste à faire.

````text
COMPTE RENDU — mise à jour du socle, chess, 24 déc. 2026

mise à jour : moteur 0.3.0 (dernière note 2026-12-22-j) → 0.3.3 (dernière note 2026-12-23-p)
État : pull request 452, fichiers protégés validés par Théo (D-0109), fusion à CI verte.

NOTES REÇUES EN ENTIER
Aucune. Les 19 notes nouvelles disent toutes « À faire : rien » : l'installeur n'en a donné que le titre. L'agent les a lues, rien n'était à faire.
2026-12-22-k à 2026-12-22-s, 2026-12-23-a à 2026-12-23-c, 2026-12-23-j à 2026-12-23-p.

FICHIERS PROTÉGÉS CHANGÉS : 66 (56 modifiés, 5 ajoutés, 5 supprimés)
Hors du moteur du socle (6) :
  modifiés : .socle/engine.lock, .claude/settings.json, .github/workflows/socle.yml, .claude/skills/socle-handoff/SKILL.md, .claude/skills/socle-update/SKILL.md
  supprimé : .claude/skills/socle-private-memory/SKILL.md
Dans .socle/engine/socle/ (60) :
  ajoutés (5) : public_copy.py, templates/socle-copy.yml, templates/socle-copy.en.yml, templates/socle-with-copy.yml, templates/socle-with-copy.en.yml
  supprimés (4) : move.py, private_setup.py, templates/skills/socle-private-memory/SKILL.md, templates/skills/socle-private-memory/SKILL.en.md
  modifiés, code (32) : __init__, archive, checks_docs, checks_memory, checks_ratchet, checks_tests, cli, config, context, direction, fingerprint, handoff, hooks, identifiers, initialization, installer, language, links, memory, messages_en, migration, mutation, private, readings, requests, review, selftest, sessions, state, tests_reader, utils (.py), adapters/README.md
  modifiés, textes (5) : CHANGES.md, CHANGES.en.md, FORMAT.md, HELP.md, HELP.en.md
  modifiés, gabarits (14), chacun en français et en anglais : AGENTS, guardrails, handoff-steps, policy, socle.yml, skills/socle-handoff, skills/socle-update
Inchangés : la politique, l'adaptateur, les garde-fous, CODEOWNERS. La section du socle d'AGENTS.md, non protégée, est régénérée.

REFUS DU HOOK : 1
Commande (abrégée) : F=$(ls memory/requests/D-0109-*.md); […] cat req-head.md req-mid.md req-tail.md > $F
Raison : écriture par le shell vers un chemin que le hook ne sait pas développer, `$F` venant d'une substitution de commande.
Suite : refaite avec le chemin écrit en toutes lettres, acceptée.

CE QUI A GÊNÉ
- L'audit de l'installeur imprime une longue ligne par fichier protégé, 66 ici, que la demande liste déjà : les étapes à suivre se retrouvent noyées en dessous.
- La politique de chess garde des commentaires sur la mémoire privée et ses commandes, retirées du socle. L'installeur montre l'écart sans dire qu'ils sont périmés. Sans effet, et seul l'humain peut les retirer.

RETOURS AU SOCLE PAS ENCORE TRANSMIS : 1
31. (vu le 22 déc. 2026, socle 0.3.0 ; toujours là en 0.3.3, relu au source) L'état donne à l'humain une action qu'il ne peut pas encore faire.
  Constat : une tâche « pour : humain » dont l'« après » nomme une tâche encore ouverte s'imprime sous « ce qui revient à l'humain » comme les autres, sans dire qu'elle attend. Dans human.py, a_faire() ne regarde que le statut de l'entrée et pour_l_humain(), jamais son « après ».
  Cas vécu : T-0108, copier des données qu'une séance d'entraînement était encore en train de lire, y figurait avec « après : T-0107 », ouverte. L'agent l'a donc redonnée à Théo à chaque récap, qui a répondu : « C'est deja fait pour les données (sauf les données du reseau en cours, qui ne sont pas encore sur le disque dur) ».
  Proposé : que l'état range à part, sous « plus tard », les actions dont l'« après » est ouvert, avec ce qu'elles attendent, et que « Pour toi » ne les reprenne pas.
````
