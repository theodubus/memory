<!-- socle: couche=backlog zone=publique -->
# B-0499 — Une passation manuelle ou automatique demandée pour cette fois se prend pour un changement de mode, ou se paie comme lui

> statut : fait · origine : J-2026-12-22-U · ref : D-0349@b61244fe, C-0046@ead713fa, J-2026-12-20-AI, ce commit · lu : backlog@d8d2f062

Le mode par défaut convient à l'humain ; il demande parfois l'autre, pour
cette fois. En mode automatique, « manuel » veut dire : ne pas laisser partir
la session programmée, parce qu'il change de compte ou veut attendre. En mode
manuel, « auto » veut dire : avancer pendant qu'il n'est pas là. Le skill
`socle-handoff` ne connaît que le changement de mode, qui lève une consigne
et en écrit une autre : le 20 décembre, l'agent a commencé à lever le mode
automatique, et Théo l'a arrêté (J-2026-12-20-AI). Six demandes en deux jours
ont chacune coûté une décision, une passation récrite et un commit.

La conception, que Théo valide (D-0349) :

- **« Manuel cette fois »** : la tâche programmée supprimée et la session
  créée archivée, rien d'autre. La passation déjà écrite se reprend telle
  quelle, avec son heure : vérifié le 22 décembre sur une origine jetable.
- **« Auto cette fois »** : la session suivante se programme, et la chaîne
  continue jusqu'au prochain message de l'humain, dans la borne de deux lots ;
  ensuite, le mode par défaut.
- Dans les deux cas, ni consigne levée, ni consigne écrite.

## Satisfait quand

- [x] une demande pour cette fois ne change jamais le mode par défaut, dans les deux sens
- [x] annuler une session programmée ne demande ni décision, ni passation récrite, ni commit
