<!-- socle: couche=backlog zone=publique -->
# T-0296 — socle-resume fait nommer la session dès la première action de son premier tour qui agit, à octets constants

> statut : fait · origine : J-2026-12-15-G · besoin : B-0447 · lu : backlog@6b6ff1be · ref : ADR-0141@dd856537, ce commit

Un commit. La place et les octets (ADR-0141, D-0289) : une étape 3 de
« Au début de chaque tour où l'agent agit » dans le gabarit de
`socle-resume` et son pendant anglais, au premier tour, la sortie de
`socle session-title running "<sujet>"` posée par `set_session_title` ;
la phrase de la fin de tour ne garde que le renommage, son statut, son
lot ou son sujet changés. Le gabarit français ne grossit pas ; la copie
protégée de ce dépôt se remet par l'installeur en mode amont. La note de
version, les prompts de mise à jour, la ligne de `sessions.py` dans
l'architecture.

## Fait quand

- [x] Un test lit, dans le skill posé en français et en anglais, l'étape 3 du début de tour qui nomme la session au premier tour, statut `running`, et le renommage à la fin de chaque tour ; `set_session_title` n'y est cité qu'une fois, et la marge du skill tient
