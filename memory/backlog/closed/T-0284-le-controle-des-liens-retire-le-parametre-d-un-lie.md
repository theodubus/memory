<!-- socle: couche=backlog zone=publique -->
# T-0284 — Le contrôle des liens retire le paramètre d'un lien relatif avant de chercher le fichier

> statut : fait · origine : J-2026-12-14-A · besoin : B-0440 · lu : backlog@929a2f7e · ref : ce commit

Dans `_verifier_lien` (`engine/socle/checks_memory.py`), la cible perd son paramètre (`?…`) avant la recherche du fichier, comme son ancre.

## Fait quand

- [x] Un test : un lien relatif `fichier.gif?v=1` vers un fichier qui existe passe ; vers un fichier absent, il reste mort
