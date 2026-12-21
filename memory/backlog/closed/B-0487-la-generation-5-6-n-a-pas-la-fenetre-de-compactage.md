<!-- socle: couche=backlog zone=publique -->
# B-0487 — La génération 5.6 n'a pas la fenêtre de compactage entière que pose l'installeur : ses sessions compactent à 380 000 jetons au lieu d'un million

> statut : fait · origine : J-2026-12-21-AQ · ref : B-0426, T-0265, ADR-0137, ce commit · lu : backlog@bdbd3ff1

Demandé par Théo le 21 décembre pour JA-0006, ses mots au journal
(J-2026-12-21-AQ). L'installeur pose la fenêtre d'un million par modèle,
nommé un à un dans le gabarit des réglages (ADR-0137), qui s'arrête à la
génération 5.5. Mesuré le même jour par `get_session`, dans ce dépôt :
une session sous Opus 5.6 a une fenêtre effective de 380 000 jetons et un
seuil de 367 000 (`source` : `experiment`) ; une session sous Opus 5.5,
980 000 et 901 600 (`source` : `settings`). Le défaut varie d'une session
à l'autre : une autre session sous Opus 5.6, sans réglage, a eu 980 000
(`source` : `model-default`, J-2026-12-21-AR).

## Satisfait quand

- [x] Une session neuve sous un modèle de la génération 5.6, dans un projet à jour, compacte à la fenêtre d'un million, comme sous la 5.5, parce que ses réglages le disent (`source` : `settings`)
