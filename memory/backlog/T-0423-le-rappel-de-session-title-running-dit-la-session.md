<!-- socle: couche=backlog zone=publique -->
# T-0423 — Le rappel de session-title running dit la session d'avant quand une passation attend, au lieu de se taire

> statut : ouvert · origine : J-2026-12-28-D · besoin : B-0550 · lu : backlog@507e081d

Quand une passation attend, le rappel nomme la session qui l'a écrite (`nommee_par`) et dit les trois cas : la session la reprend, ses étapes
suffisent ; elle ne la reprend pas mais part de sa branche, elle archive cette session aux conditions de la reprise ; sinon, elle la laisse,
et le récap le dit à l'humain avec son lien. Une fois par session, comme aujourd'hui.

## Fait quand

- [ ] un test lit le rappel et la session nommée quand une passation attend, dans les deux langues, et son silence au second appel
- [ ] les cas où il se tait aujourd'hui pour une autre raison (hors du cloud, passation retirée par cette session) se taisent encore
