<!-- socle: couche=backlog zone=publique -->
# T-0314 — Le contrôle des liens de la fin de tour ne bloque plus : ses constats sont donnés à l'agent au tour suivant

> statut : fait · origine : J-2026-12-16-K · ref : D-0304, ce commit · besoin : B-0464 · lu : backlog@93b57827

Un commit, sur la décision de Théo (D-0304), l'option (b) de B-0464 :
le contrôle des liens de la fin de tour (`links.problemes`, appelé par
le hook `Stop`) ne bloque plus le tour ; ses constats sont gardés, puis
donnés à l'agent au tour suivant, qui corrige le lien dans sa réponse.
D'abord la spécification (par quel hook le tour suivant les reçoit, ce
qui se garde et où, quand ils s'effacent) et le modèle de menace dans
B-0464 : le garde-fou s'assouplit sur décision de Théo, un lien mort
pouvant parvenir à l'humain entre-temps. Les autres contrôles de fin de
tour ne changent pas. Une valeur attendue d'un test qui affirme le
blocage change sur D-0304, qui le nomme ; son défaut injecté et son
témoin sain dans `engine/socle/selftest.py` ; une note de version.

## Fait quand

- [x] Un test voit un message au lien mort finir le tour sans blocage, puis le constat donné à l'agent au tour suivant (`test_un_lien_mort_finit_le_tour_puis_l_agent_le_recoit_au_tour_suivant`, `tests/test_liens.py`)
