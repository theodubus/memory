<!-- socle: couche=backlog zone=publique -->
# T-0312 — La section du socle d'AGENTS.md dit que « Pour toi » ne porte jamais une proposition que l'humain peut ignorer

> statut : fait · origine : J-2026-12-16-I · ref : D-0301, ce commit · besoin : B-0462 · lu : backlog@e6f2507d

Un commit, sur la décision de Théo (D-0301) : une consigne plus nette,
pas un contrôle de fin de tour. Le gabarit d'`AGENTS.md`, en français et
en anglais, à la ligne qui définit `Pour toi :` : il ne porte que ce que
l'humain doit décider ou faire, jamais une proposition qu'il peut
ignorer ni ce que l'agent fera de lui-même, qui vont sous `Ensuite :`.
La section du socle de l'`AGENTS.md` de ce dépôt suit (l'installeur en
mode amont), sa marge de 600 octets gardée ; une note de version. Va
avec T-0311, qui change le même gabarit.

## Fait quand

- [x] Un test lit, dans la section du socle d'`AGENTS.md` posée en français et en anglais, que « Pour toi » ne porte jamais une proposition que l'humain peut ignorer (`test_la_section_dit_l_arbitrage_temporaire_et_ce_que_pour_toi_ne_porte_jamais`, `tests/test_skills.py`)
