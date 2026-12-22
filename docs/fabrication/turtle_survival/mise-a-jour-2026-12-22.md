# La mise à jour de turtle_survival du 22 décembre 2026, et son tri

Théo a lancé la mise à jour par « mets à jour le socle » dans une session
de turtle_survival (D-0337), puis a collé son compte rendu dans la
conversation de l'atelier le 22 décembre (J-2026-12-22-A), avec celui de
chess (`docs/fabrication/chess/mise-a-jour-2026-12-22.md`). Le texte est
celui de turtle_survival, tel quel, dans un bloc : ses chemins et ses
identifiants sont ceux de turtle_survival.

````text
La mise à jour du socle

• Ligne de l'installeur : « mise à jour : moteur 0.2.0 (dernière note 2026-12-15-e) → 0.2.0 (dernière note 2026-12-21-o) ».
• Elle apporte 38 notes de version ; trois demandaient un geste :
  ◦ 2026-12-21-l : .claude/settings.json change (fenêtre de compactage d'un million de jetons pour Opus et Sonnet 5.6, et une clé générale). Il est compté dans D-0130.
  ◦ 2026-12-21-g : l'état prévient maintenant quand la mémoire canonique ou les consignes approchent de leur budget. Il ne signale rien ici, donc rien à faire.
  ◦ 2026-12-20-h : la revue de cap, nouvelle. Un relecteur sans contexte juge si le travail sert le but du projet. Elle est déjà due (30 lots clos, aucune revue tenue) ; je la ferai à la clôture de L-0033.
• 51 fichiers protégés changent : le moteur, son verrou, les skills (dont socle-direction-review, nouveau) et les réglages. Ils sont listés dans D-0130.
• Inchangés : ta politique, l'adaptateur, les garde-fous, CODEOWNERS et la CI. Aucun adaptateur Python n'a été posé (C-0007).
• Deux points de l'installeur où je n'ai rien fait :
  ◦ Ta politique diffère de son modèle par ta ligne qui autorise la fusion par l'agent. Le modèle ajoute aussi un réglage commenté, [handoff] week_ceiling. Je n'y ai pas touché, elle est à toi.
  ◦ Le réglage [direction_review] every_batches n'est pas déclaré dans les garde-fous. Sans lui, la revue de cap revient tous les 5 lots.
• Un seul refus du hook : le git commit qui retirait la passation. memoire.references ne trouvait pas le commit 935b161, gardé seulement par des étiquettes cite/* que le clone n'avait pas. J'ai récupéré ces étiquettes et il est passé ; le moteur nouveau le fait seul (note 2026-12-16-f).
• Ce qui a gêné : l'état et les étapes de reprise disent de lancer prune-branches sans exception, alors qu'il fermerait une pull request ouverte. Je l'ai noté dans docs/retours-socle.md : https://github.com/theodubus/turtle_survival/blob/5d6058bdbb8d15ba27e3eea886d3e0b261de30d0/docs/retours-socle.md
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier. L'entrée
de `turtle_survival:docs/retours-socle.md` n'a pas été lue : l'atelier ne
lit aucun autre dépôt (C-0011@2c259378).

- **`prune-branches` et la pull request ouverte** : fondé, vérifié dans le
  code. La branche de la session d'avant, contenue dans la branche de
  travail poussée, se supprime sans regarder si une pull request en part ;
  ADR-0114 l'acceptait. L'état en prévenait l'humain (« une pull request
  ouverte qui en part se fermerait avec elle »), et ne le dit plus depuis
  qu'il donne ces branches à l'agent. Depuis ADR-0149, la session qui
  reprend garde justement ouverte la pull request de l'autre jusqu'à la
  fusion de la sienne : l'état lui dit de supprimer la branche pendant ce
  temps, l'étape de la reprise d'attendre la fusion. Entre dans JA-0006 :
  B-0491.
- **La référence au commit que seules gardent des étiquettes `cite/*`** :
  corrigé depuis la version qu'avait turtle_survival (note
  `2026-12-16-f`). Rien à faire.
- **La revue de cap due sur 30 lots** : le comportement voulu, le même que
  chez chess le 21 décembre. Rien à faire.
- **`[handoff] week_ceiling` et `[direction_review] every_batches`** :
  deux réglages dont le défaut vaut sans eux, écartés au tri de la mise à
  jour de chess du 21 décembre
  (`docs/fabrication/chess/mise-a-jour-2026-12-21.md`). Écartés de même.
