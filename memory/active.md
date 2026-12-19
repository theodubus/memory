<!-- socle: couche=actif zone=publique -->
# Chantier actif

Réécrit et borné ; ce qui en sort va au journal.

## En cours

L-0087 est en cours (J-2026-12-19-B) : T-0314 est faite et close
(J-2026-12-19-C, ADR-0144), les liens seuls ne relancent plus le tour ;
sa revue adversariale est faite, son bloquant corrigé (J-2026-12-19-D).
La demande D-0311, qui nomme les tests et les cas de l'auto-test dont le
scénario change, attend la réponse de Théo (J-2026-12-19-E) ; le lot ne
fusionne qu'après elle.

## Prochaines étapes

1. La réponse de Théo à D-0311 consignée (`socle answer`), commitée et
   poussée ; selon elle, rien à changer (`valider`), les tests de B-0371
   retirés (`retirer`), ou les scénarios retirés et la question du
   comportement reposée (`refuser`).
2. L-0087 clos (`socle close L-0087 --usage …`), son coût au journal, la
   feuille de route collée ; sa pull request fusionnée par l'agent, CI
   verte ; la distribution vérifiée ; `prune-branches`.
3. Le lot suivant, formé sur le backlog ouvert (T-0311, T-0312 sont
   prêtes) ; au prochain tour de retours des pilotes, la question de
   C-0035@3e1f2526 à Théo ; puis B-0101, JA-0003 (B-0391), B-0104,
   B-0158, B-0188, B-0369.
