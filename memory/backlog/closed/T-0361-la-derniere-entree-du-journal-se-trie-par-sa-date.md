<!-- socle: couche=backlog zone=publique -->
# T-0361 — La dernière entrée du journal se trie par sa date, puis par la longueur et l'ordre de sa lettre

> statut : fait · origine : J-2026-12-22-AO · besoin : B-0510 · lu : backlog@5d77ef5d · ref : ce commit

Le tri est dans `engine/socle/state.py`, sur l'identifiant en texte. Regarder
si une autre sortie trie de même les identifiants du journal.

## Fait quand

- [x] Un test : avec les entrées Z, AA et AD d'un même jour, l'état donne AD ; une entrée A du lendemain passe devant
