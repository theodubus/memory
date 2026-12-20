<!-- socle: couche=backlog zone=publique -->
# T-0320 — La passation programmée part quand le prochain lot n'attend plus que sa revue et sa livraison, ou qu'une tâche est prête hors de lui, sans compter une tâche pour l'humain

> statut : fait · origine : J-2026-12-20-G · besoin : B-0473 · lu : backlog@4ecdc010 · ref : ce commit

Un commit. La borne de `socle handoff write --scheduled`
(`lot_de_l_etat`, `engine/socle/handoff.py`) ne compte, dans un lot,
que ses tâches prêtes ou en cours : un lot dont toutes les tâches sont
closes, qui n'attend plus que sa revue, sa livraison et sa clôture, la
fait refuser, et de même une tâche prête hors du lot. À l'inverse, sans
lot, une tâche prête pour l'humain (`pour : humain`) suffit à la faire
partir, quand rien ne peut avancer sans lui. La borne compte désormais
ce que l'agent mène sans l'humain : une tâche du lot à reprendre, le lot
dont tout ce qu'il attend est clos, ou une tâche prête hors de lui qui
ne revient pas à l'humain. Le message de refus ne change pas ; la phrase
du skill `socle-handoff` et celle du guide le disent ; une note de
version.

## Fait quand

- [x] Un test : un lot dont toutes les tâches sont closes, et un lot qui attend une demande alors qu'une tâche est prête hors de lui, laissent partir la passation programmée
- [x] Un test : un lot qui attend une demande, avec pour seule tâche prête une tâche pour l'humain, la fait toujours refuser, et sans lot de même
