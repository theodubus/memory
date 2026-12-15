<!-- socle: couche=backlog zone=publique -->
# T-0298 — Le skill socle-update, son gabarit dans les deux langues, nommé par AGENTS.md et le guide, sa note de version

> statut : fait · origine : J-2026-12-15-T · ref : ADR-0143, D-0299@9e9f22cb, ce commit · besoin : B-0450 · lu : backlog@b7cad888

Un commit. Le gabarit du skill, `engine/socle/templates/skills/socle-update/SKILL.md`
et `SKILL.en.md`, à la place et aux octets d'ADR-0143 ; la section du
socle d'`AGENTS.md` le nomme dans les deux langues, et la copie de ce
dépôt suit (l'installeur en mode amont, B-0429) ; le guide remplace son
prompt de session cloud par la phrase à dire et le prompt court d'un
projet qui n'a pas encore le skill ; la note `2026-12-15-e`. Les deux
valeurs attendues de `tests/test_skills.py` qui listent les skills posés
gagnent `socle-update`, sous D-0299, que Théo a validée
(J-2026-12-15-U).

## Fait quand

- [x] Un test lit, dans le skill que l'installeur pose en français et en anglais, sa description qui le fait charger quand l'humain demande de mettre à jour le socle, et ses étapes : le clone du dépôt public, l'installeur sans adaptateur ni propriétaire, les notes, « Et maintenant », la pull request, `socle ci`
- [x] Un test lit, dans le guide des deux langues, le prompt court qui fait lire le gabarit du skill dans le clone du socle
