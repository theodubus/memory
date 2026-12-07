<!-- socle: couche=backlog zone=publique -->
# T-0268 — La reprise suit la garde sans charger socle-handoff ; socle-resume prend ses remises à zéro encore à venir et ne liste pas les réveils d'une session réveillée par sa passation

> statut : fait · origine : J-2026-12-05-D · besoin : B-0402 · lu : backlog@a3551626 · après : D-0265, T-0267 · ref : ce commit

La section du socle des gabarits `AGENTS.md` et `AGENTS.en.md` : un
premier message qui demande de reprendre lance `git fetch --prune origin`
puis `python3 .socle/socle handoff check`, et suit les étapes qu'elle
imprime (T-0267) ; le skill `socle-handoff` se charge sur un refus de la
garde, ou pour écrire une passation. Le gabarit de `socle-handoff`,
français et anglais, le dit (« La session neuve »), et sa description
aussi. Le gabarit de `socle-resume`, français et anglais : une session
réveillée par sa passation programmée arme ses réveils sur les remises à
zéro que la garde a imprimées, encore à venir, sans relire `list_events`,
et ne liste pas les réveils à son premier tour (la session d'avant a
retiré les siens au rangement, et `create_session` n'en donne aucun). Une
décision le consigne.

## Fait quand

- [x] Un test du texte des gabarits affirme la reprise sans le skill et les réveils sur les heures de la garde, en français et en anglais
