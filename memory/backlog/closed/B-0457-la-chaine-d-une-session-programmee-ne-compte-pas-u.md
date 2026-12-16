<!-- socle: couche=backlog zone=publique -->
# B-0457 — La chaîne d'une session programmée ne compte pas un message de l'humain écrit dans la session d'avant ou relayé par elle : la session s'arrête à tort sur la borne

> statut : fait · origine : J-2026-12-16-E · lu : backlog@61369264 · ref : ce commit

Le constat 13 de chess du 16 décembre (J-2026-12-16-E) : pendant le premier lot
d'une session programmée, l'humain a répondu dans la session qui l'avait
programmée, qui a relayé sa réponse mot pour mot (`send_message`).
L'agent, comptant la borne sur sa seule session (« 0 si l'humain a écrit
dans la session »), a jugé deux lots menés sans message et n'a pas
programmé la suite : une génération de chess a attendu sa relève six
heures. Théo, mot pour mot : « Et pourquoi ne pas avoir lancé/programmé
toi même la session suivante ? On est pas au bout des 8 sessions de
claude code ni aux 2 sans message (j'ai envoyé un message dans la
session précédente) ». Une gêne que Théo nomme (C-0036@1dd1e2aa). La
règle est dans le skill `socle-handoff` (« Les bornes ») et dans l'étape
« chaine » de `engine/socle/templates/handoff-steps.md`. Chess proposait
une option de `handoff write` ; la règle de la chaîne suffit, l'agent
calculant déjà le nombre qu'il passe à `--chain`.

## Satisfait quand

- [x] Un message de l'humain relayé par une autre session, ou écrit dans la session d'avant depuis sa passation, remet la chaîne à 0, et l'agent le lit dans la règle de la chaîne
