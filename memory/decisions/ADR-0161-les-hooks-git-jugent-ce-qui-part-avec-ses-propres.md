<!-- socle: couche=decisions zone=publique -->
# ADR-0161 — Les hooks git jugent ce qui part avec ses propres garde-fous, lus dans l'index ou le commit jugé

> statut : acceptée · date : 2026-12-22 · source : B-0496@91648eac, T-0346@47f38762, ADR-0115@26dbd522, J-2026-12-22-M@f7e5ae45 · lu : decisions@9cfa4e0e

## Contexte

Les hooks avant commit et avant push jugent l'index ou le commit qui part,
et non l'arbre de travail. Les fichiers jugés s'y lisent bien, mais les
garde-fous qui les jugent venaient de l'arbre. Chez JustCook, le 22
décembre, une clé relevée dans l'arbre et pas encore commitée a fait refuser
le push de la demande seule, qui ne la portait pas ; rejoué ici sur un clone
jetable. Dans l'autre sens, un assouplissement commité puis défait dans
l'arbre passait les hooks, et la CI seule le refusait.

ADR-0115 écarte déjà, pendant une mise à jour, les constats que la base a
aussi ; celui-ci n'y était pas, la base n'ayant pas la clé relevée.

## Décision

Chaque contexte qu'un hook git juge à une révision (l'index, le dernier
commit, le commit de tête de chaque référence qui part, la base d'ADR-0115)
lit ses garde-fous et ses adaptateurs à cette même révision, par
`Projet.juge_a`. Les deux ensemble : l'installeur qui ajoute un langage pose
son adaptateur, et ses modules « à mesurer » dans les garde-fous ; lus à deux
endroits, ils se contredisaient, ce que la revue du lot a montré. Une révision sans
garde-fous garde ceux de l'arbre. Des garde-fous illisibles dans ce qui part
le font refuser ; illisibles dans l'arbre seul, ils ne comptent plus.

La politique et le verrou viennent toujours de l'arbre : ils
sont protégés, une mise à jour les y laisse en attendant la réponse de
l'humain, et le moteur qui juge est celui de l'arbre. La fin de tour et
`verify` jugent l'arbre, avec ses garde-fous, comme avant.

Écarté : une exception de plus pour la mise à jour, qui laissait le défaut à
tout autre commit partiel.

## Conséquences

Une demande seule part quoi que l'arbre garde, et un assouplissement
s'arrête au hook qui le voit partir. Une lecture de git de plus par hook. Se
défait en retirant les appels à `juge_a` d'`engine/socle/hooks.py`.
