<!-- socle: couche=backlog zone=publique -->
# L-0090 — Lot — la reprise et la passation programmée : la pull request de la session d'avant menée à la fusion, et la borne qui ne bloque plus un lot qui n'attend que sa livraison

> statut : fait · origine : J-2026-12-20-P · après : T-0316, T-0320 · lu : backlog@4ecdc010 · utilisation-début : 51 % @ 2026-12-20T08:10:00Z, 85 % @ 2026-12-20T20:00:00Z · ref : ce commit · utilisation-fin : 66 % @ 2026-12-20T08:10:00Z, 87 % @ 2026-12-20T20:00:00Z

Deux tâches sur la passation et sa garde, qui touchent les mêmes
fichiers : `engine/socle/handoff.py`, `engine/socle/templates/handoff-steps.md`
et sa traduction, le skill `socle-handoff`, le guide et les notes de
version. T-0316 change le texte des étapes que la garde imprime sous une
politique qui permet la fusion à l'agent (D-0315) ; T-0320, la borne de
`socle handoff write --scheduled` (B-0473).
