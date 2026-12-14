<!-- socle: couche=backlog zone=publique -->
# T-0285 — socle new request --protected écrit dans « Éléments cités » les fichiers protégés à approuver, une ligne d'empreinte chacun

> statut : fait · origine : J-2026-12-08-E · besoin : B-0434 · lu : backlog@3158898b · ref : ce commit

Un commit : `socle new request "<décision>" --protected` pose la demande
et écrit dans « Éléments cités » une ligne d'empreinte (ADR-0058) par
fichier protégé que `socle approve` approuverait (`fichiers_a_approuver`,
`engine/socle/cli.py`), son chemin et son empreinte nouvelle, ou le mot
« supprimé » ; sans fichier à approuver, refus sans rien écrire. Sa note
de version, française et anglaise.

## Fait quand

- [x] Un test : après une mise à jour qui change des fichiers protégés, la demande posée avec `--protected` porte une ligne par fichier, que `ligne_d_empreinte` reconnaît, avec l'empreinte que `protege.fichiers` attend
- [x] Un test : un fichier protégé supprimé s'y écrit avec le mot du projet ; sans fichier à approuver, la commande refuse et n'écrit rien ; `--protected` hors d'une demande est refusé
