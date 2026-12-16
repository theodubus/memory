<!-- socle: couche=backlog zone=publique -->
# L-0084 — Lot — les skills de la mise à jour et de la passation : la pull request d'une autre session, la demande d'un bloc, la session hors lot, la chaîne

> statut : fait · origine : J-2026-12-16-E · après : T-0300, T-0302, T-0303, T-0306 · lu : backlog@61369264 · utilisation-début : 50 % @ 2026-12-16T14:30:00Z, 66 % @ 2026-12-21T02:00:00Z · ref : ce commit · utilisation-fin : 59 % @ 2026-12-16T14:30:00Z, 68 % @ 2026-12-21T02:00:00Z

Quatre tâches de JA-0006 sur les gabarits des skills du produit :
`socle-update` (T-0300, T-0303), `socle-request` (T-0302) et
`socle-handoff` avec l'étape « chaine » de la garde (T-0306), plus
l'option de `socle session-title` qui nomme une session hors lot
(T-0303). Aucun garde-fou : relu par l'agent lui-même (`socle-review`),
sauf au-delà de 150 lignes. Mené avant L-0085, dont B-0456 est de
priorité haute, parce que la fenêtre de cinq heures ne tient pas un lot
à revue adversariale dans la session du 16 décembre (C-0014@e1bd0f89).

## Revues

### Passe 1 — 2026-12-16

Commits : e6466711..3e7beac8
- Relu par l'agent lui-même, dossier complet (le dossier court refuse les copies protégées) : chaque critère « Fait quand » a son test ; aucun bloquant
- Ouvre : rien
