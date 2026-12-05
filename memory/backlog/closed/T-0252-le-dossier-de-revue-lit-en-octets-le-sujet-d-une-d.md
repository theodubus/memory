<!-- socle: couche=backlog zone=publique -->
# T-0252 — Le dossier de revue lit en octets le sujet d'une décision de séance, et ne cite pas un binaire

> statut : fait · origine : J-2026-12-05-A · besoin : B-0413 · lu : backlog@c68c35ac · ref : ce commit

`contenus_approuves` compare les octets des deux versions, compte leur
taille en octets, et réduit à son chemin et sa taille un fichier qui a un
octet nul ou ne se décode pas en UTF-8.

## Fait quand

- [x] `test_un_sujet_binaire_inchange_ne_se_dit_ni_change_ni_cite` (`tests/test_revue.py`) échoue sur le commit parent et passe
