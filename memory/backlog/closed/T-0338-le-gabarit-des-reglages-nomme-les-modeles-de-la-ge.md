<!-- socle: couche=backlog zone=publique -->
# T-0338 — Le gabarit des réglages nomme les modèles de la génération 5.6, et une session neuve montre leur fenêtre de compactage entière

> statut : fait · origine : J-2026-12-21-AQ · ref : ADR-0137, ce commit · besoin : B-0487 · lu : backlog@bdbd3ff1

Un commit : les modèles à 1M de la génération 5.6 ajoutés au gabarit des
réglages (`engine/socle/templates/settings.json`, `modelSettings`), leurs
identifiants vérifiés dans la documentation (connus à ce jour :
`claude-opus-5-6` et `claude-sonnet-5-6` ; Fable 5.2 et Haiku 5.5 y sont
déjà), les modèles de repli gardés ; la note de version, française et
anglaise. Les réglages de ce dépôt sont protégés : l'installeur les pose,
et Théo les approuve par une demande. Peser, sans l'imposer, si la liste
peut ne plus se périmer à chaque génération : l'état d'une session dit
déjà d'où vient sa fenêtre.

## Fait quand

- [x] Un test de l'installeur lit la fenêtre posée pour chaque modèle de la génération 5.6, les autres réglages gardés
- [x] Une session neuve sous Opus 5.6 dans ce dépôt, ses réglages approuvés, montre la fenêtre entière (`autocompact_state` de `get_session`) et sa `source` à `settings`, notée au journal
