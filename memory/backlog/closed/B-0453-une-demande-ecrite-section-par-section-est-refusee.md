<!-- socle: couche=backlog zone=publique -->
# B-0453 — Une demande écrite section par section est refusée à chaque écriture tant qu'une section garde le gabarit : le skill socle-request ne dit pas de l'écrire d'un bloc

> statut : fait · origine : J-2026-12-16-B · lu : backlog@bc484cfa · ref : ce commit

Relevé par les deux pilotes à leur mise à jour du 16 décembre
(J-2026-12-16-B) : l'agent de turtle_survival a modifié en partie sa
demande D-0128, celui de chess n'a rempli que le contexte de D-0082 ;
le hook a refusé chaque écriture (« demande hors contrat »), puisqu'il
juge la demande entière après l'écriture (`hooks.py`, le linter des
demandes), et chaque agent l'a réécrite d'un bloc. Chaque demande
coûte ainsi un refus de plus. Le skill `socle-request` ne dit pas que la
demande s'écrit d'un bloc, toutes ses sections remplies : une ligne de
documentation suffit, le cas restant bénin (D-0165).

## Satisfait quand

- [x] Le skill `socle-request`, dans les deux langues, dit d'écrire une demande d'un bloc, toutes ses sections remplies, le hook jugeant la demande entière à chaque écriture
