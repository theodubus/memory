<!-- socle: couche=backlog zone=publique -->
# B-0529 — La fin de tour prend le nom d'un test cité dans « Pour toi » pour une branche à supprimer, et refuse le récap

> statut : fait · origine : J-2026-12-24-K · lu : backlog@8a41fdf5 · ref : J-2027-01-01-A, J-2027-01-01-B

Vu ici le 24 décembre : le récap demandait à Théo d'accepter un test changé, dans un paragraphe qui disait aussi « supprimer »
et « branche », pour d'autres choses. Lu dans `branches_a_supprimer_citees` (`engine/socle/links.py`) : sur une telle ligne,
tout nom entre accents graves que git accepterait pour une branche en est une. Le refus dit alors deux fois de retirer une
branche que personne n'a citée, et le récap se refait.

Une piste : ne juger que les noms qui suivent « branche » de près, ou écarter un nom qu'un fichier du dépôt porte déjà.

**Revenu dans un projet** le 1er janvier (issue 253, Alarme-B-0044), sous la 0.7.4 : « supprimer le test `test_exemple`. Il est déjà retiré de ma branche… ». La réserve se lève, et le
besoin rejoint JA-0006.

## Modèle de menace

Le refus arrête une branche donnée à supprimer que l'origine n'a plus (D-0178@9bb47d77), et une branche donnée sans la page où la supprimer. Il laisse passer une branche dont le nom est aussi
un mot du code, quand « branche » ne l'introduit pas : les branches de l'agent, `claude/…`, n'en sont pas.

## Satisfait quand

- [x] Un récap qui cite un test, une fonction ou une valeur à côté des mots « supprimer » et « branche » passe la fin de tour
- [x] Une branche donnée à supprimer que l'origine n'a plus est toujours signalée
