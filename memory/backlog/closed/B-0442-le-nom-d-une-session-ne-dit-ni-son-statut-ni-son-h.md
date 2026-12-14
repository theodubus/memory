<!-- socle: couche=backlog zone=publique -->
# B-0442 — Le nom d'une session ne dit ni son statut, ni son heure, ni son dépôt, ni son sujet

> statut : fait · origine : J-2026-12-14-A · lu : backlog@929a2f7e · ref : ce commit

Le retour 3 de chess du 14 décembre (J-2026-12-14-A) : le nom d'une
session programmée, fixé à sa création (« Passation — <lot> — part le
<jour> à <heure> »), ne change plus, même quand elle a fini ; celles que
l'humain ouvre s'appellent « Reprends ». Parmi quelque 150 sessions de
plusieurs dépôts, Théo ne voit plus laquelle est laquelle. Chess applique
le format que Théo y a choisi parmi cinq :
`<statut> <JJ/MM HHhMM> · <dépôt> · <lot> · <sujet>`, l'heure de départ
de la session à l'heure de l'humain, quatre statuts qui disent ce que
l'humain doit faire : ⏳ programmée, pas encore partie ; ▶️ un tour
tourne ; ✋ à toi, rien ne repart sans l'humain (une décision, une
action ou un blocage, que le sujet nomme ; pas un point permanent du
récap) ; ✅ terminée, suivi de « → <heure> » quand une suite est
programmée.

Vérifié : `socle-handoff` fixe le titre à la création (`create_session`,
`title`) ; aucun skill ne le récrit (`set_session_title`).

Le nom se récrit à la fin de chaque tour qui agit : un appel de plus par
tour, que le cinquième critère de JA-0006 compte.

## Satisfait quand

- [x] Une session cloud porte, à la fin de chaque tour qui agit, un nom de ce format, que la passation programmée pose dès la création
