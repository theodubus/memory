<!-- socle: couche=backlog zone=publique -->
# T-0389 — Toute session qui a passé la main s'archive sans regarder unpushed_work, à chaque rang de la chaîne et dans le balayage

> statut : fait · origine : J-2026-12-23-BC · besoin : B-0522 · lu : backlog@ffac9497 · ref : ce commit

La suggestion 3 de la revue de cap 27, que Théo retient (D-0374). Les étapes `chaine`, `chaine-d-avant` et `renommer` de
`engine/socle/templates/handoff-steps.md`, et leur version anglaise. Une session coupée sans passation garde ses
conditions : archiver libère son conteneur, sans retour.

## Fait quand

- [x] Un test : les trois étapes, dans les deux langues, archivent toute session dont une autre a retiré la passation
- [x] Un test joue la commande que donne l'étape, et lit qui a écrit et qui a retiré la passation
