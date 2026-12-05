<!-- socle: couche=backlog zone=publique -->
# B-0414 — prepare-commit-msg pose les trailers avant les lignes du corps en dièse d'un message donné : le push est refusé sur hooks.trace

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : ce commit

Le retour 8 de chess, vu le 3 décembre (J-2026-12-05-A). Avec
`git commit -F`, git garde les lignes qui commencent par `#` ;
`_ecrire_les_trailers` (`engine/socle/hooks.py`) sortait toute ligne en
`#`, où qu'elle soit, et la recollait après les trailers : le message
finissait sur elle, le bloc de trailers n'était plus le dernier
paragraphe, et `hooks.trace` refusait le push alors que les hooks
avaient tiré. Chez chess, un attribut Rust `#[ignore]` dans le corps.

## Satisfait quand

- [x] Un message donné par `-m` ou `-F` garde ses lignes en `#` à leur place, et ses trailers dans le dernier paragraphe
- [x] Sous l'éditeur, les commentaires du bas de git restent sous les trailers
