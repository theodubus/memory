<!-- socle: couche=backlog zone=publique -->
# T-0278 — Le skill socle-batch dit de relancer sans demander un sous-agent qu'une interruption de l'humain a arrêté

> statut : fait · origine : J-2026-12-07-AP · besoin : B-0431 · lu : backlog@49f25335 · ref : ce commit

Une phrase dans le gabarit du skill `socle-batch`, en français et en
anglais (`engine/socle/templates/skills/socle-batch/`), là où il dit
qu'un sous-agent arrêté se reprend : arrêté par une interruption de
l'humain, il se relance, ou se poursuit par un message, sans le lui
demander, sauf si l'humain a dit d'arrêter. La copie protégée de
`.claude/skills/` remise par l'installeur relancé en mode amont ; la
note de version, française et anglaise.

## Fait quand

- [x] Un test lit la phrase dans les deux langues du gabarit du skill
