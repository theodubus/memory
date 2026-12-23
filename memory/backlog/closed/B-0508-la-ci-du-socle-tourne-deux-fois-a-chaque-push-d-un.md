<!-- socle: couche=backlog zone=publique -->
# B-0508 — La CI du socle tourne deux fois à chaque push d'une pull request, et les exécutions s'empilent

> statut : fait · origine : J-2026-12-22-AL · ref : D-0354, ce commit · lu : backlog@19e780c6

Vu chez Alarme à sa mise à jour du 22 décembre
(`docs/fabrication/alarme/mise-a-jour-2026-12-22.md`) : le workflow du socle se
lance pour le push et pour la pull request, auto-test compris, 4 minutes
chacun. Trois push rapprochés y ont empilé leurs exécutions, et la fusion les
attend.

Théo a tranché sur la suggestion 2 de la revue de cap 25 (D-0354) : dans un
projet, l'auto-test ne se joue en CI que si le moteur du socle a changé, et sur
la branche par défaut. Il ne lit rien du projet : son verdict ne dépend que du
moteur, de Python et de git, et `moteur.empreinte` refuse déjà un moteur qui
diffère de son verrou.

## Spécification

1. `socle ci`, sans option, joue l'auto-test si l'un de ces cas est vrai, et
   sinon dit en une ligne qu'il ne le joue pas, et pourquoi :
   - le mode amont, où le moteur est la source : l'atelier ne change pas ;
   - la branche par défaut, ou une étiquette ;
   - aucune base connue ;
   - le moteur, son verrou ou le workflow du socle a changé depuis la base.
2. La base est celle que le workflow donne déjà. Pour un push, c'est le push
   d'avant ; pour une pull request, sa base : une mise à jour rejoue donc
   l'auto-test à chaque push de sa pull request.
3. Le travail garde son nom, et se lance toujours : seul l'auto-test se saute à
   l'intérieur. Une protection de branche et la fusion par l'agent n'attendent
   rien de nouveau.
4. Un push plus récent annule les exécutions du précédent, pour le même
   événement et la même branche (`concurrency`). Jamais sur la branche par
   défaut, où une exécution en attente serait annulée aussi : chaque commit y a
   son propre groupe. Le push et la pull request n'ont pas le même groupe : l'un
   n'annule pas l'autre sur un même commit.
5. `.github/workflows/python-versions.yml`, de l'atelier seul, suit le point 4.

## Modèle de menace

L'auto-test arrête un moteur dont un contrôle n'attrape plus son défaut. Un
moteur changé le rejoue avant sa fusion, puis une fois fusionné. Ce qui passe :
une image de CI qui change de git ou de Python ne se voit qu'à la fusion
suivante, ce que Théo accepte (D-0354). La base d'un push est le push d'avant,
même quand son exécution a été annulée : ce que celui-là a changé, moteur
compris, n'est alors jugé que par la pull request, dont la base est la sienne,
et par la branche par défaut après la fusion. Il ne protège pas contre qui
réécrirait le workflow, un fichier protégé.

## Satisfait quand

- [x] Dans un projet, un push qui ne touche pas au moteur ne joue pas l'auto-test, et le dit
- [x] Un push plus récent n'attend pas les exécutions du précédent
