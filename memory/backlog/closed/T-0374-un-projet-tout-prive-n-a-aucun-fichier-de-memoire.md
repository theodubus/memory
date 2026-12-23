<!-- socle: couche=backlog zone=publique -->
# T-0374 — Un projet tout privé n'a aucun fichier de mémoire en public, et sa fin de tour voit la mémoire privée changer

> statut : fait · origine : J-2026-12-23-N · besoin : B-0515 · lu : backlog@30630287 · ref : ce commit

La spécification de B-0515, point 3. `format_memoire` et `retard`
(`engine/socle/checks_memory.py`), `_poser_memoire` (`engine/socle/installer.py`),
`convertir_le_projet` (`engine/socle/conversion.py`).

## Fait quand

- [x] Un test : un projet tout privé, sans aucun fichier de mémoire en public, passe la fin de tour, le commit et la CI, du code changé compris
- [x] Un défaut injecté : du code changé sans que la mémoire privée change est refusé en fin de tour ; son témoin sain passe
- [x] Un test : la mise à jour d'un projet tout privé ne repose aucun fichier de mémoire en public
