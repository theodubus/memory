<!-- socle: couche=backlog zone=publique -->
# T-0395 — Ce qui revient à l'humain ne compte que ce qu'il peut faire ; le reste se dit à part, avec ce qu'il attend

> statut : fait · origine : J-2026-12-24-J · besoin : B-0527 · lu : backlog@b0141062 · ref : ce commit

La spécification de B-0527, dans `engine/socle/human.py`, `engine/socle/state.py` et `engine/socle/roadmap.py`, avec
`FORMAT.md`, le guide et une note de version.

## Fait quand

- [x] Un test : une action de l'humain qui attend une entrée ouverte, ou une demande sans réponse, n'est ni dans ce qui lui
      revient ni sous « Pour toi » ; l'état et la feuille de route la disent à part, avec ce qu'elle attend
- [x] Un test : ce qu'elle attendait clos, elle revient
