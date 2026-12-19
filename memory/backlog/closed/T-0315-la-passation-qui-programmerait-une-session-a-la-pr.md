<!-- socle: couche=backlog zone=publique -->
# T-0315 — La passation qui programmerait une session à la profondeur maximale de la plateforme le dit à l'humain, et aucune session ne se fait armer de réveils qu'elle ne peut pas armer

> statut : fait · origine : J-2026-12-19-J · besoin : B-0467 · lu : backlog@01482dd6 · ref : ce commit

Un commit. Une borne de plus au skill `socle-handoff` (« Les bornes »),
dans son gabarit français et anglais : la session dont la suivante serait
à la profondeur maximale de la lignée de la plateforme (`lineage` de
`get_session` : `depth` + 1 au moins `limit`) ne programme rien et passe
au prompt à copier, en disant pourquoi ; la session à cette profondeur ne
pourrait ni armer ses réveils de reprise ni passer la main. Une ADR dit
le choix, contre l'autre voie de chess (programmer la session et
prévenir l'humain qu'elle n'aura aucun réveil). Le skill garde sa marge
sous son plafond de 10 000 octets ; la copie protégée de ce dépôt suit
(l'installeur en mode amont) ; une note de version.

## Fait quand

- [x] Un test lit la borne de la profondeur de lignée dans le gabarit du skill `socle-handoff`, en français et en anglais (`test_la_borne_de_la_profondeur_de_lignee`, `tests/test_skills.py`)
