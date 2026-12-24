<!-- socle: couche=demandes zone=publique -->
# D-0376 — La CI du socle ne se joue plus deux fois par push : le test du workflow posé attend `branches: ["main"]` sous `push:`

> date : 2026-12-24 · forme : séance

## Question posée

**La CI en double : me donnes-tu ton accord pour changer le test ?** Tu m'as demandé mon avis, je ne le prends pas pour un oui. Le test est `test_la_ci_posee_ecarte_les_branches_jetables_des_envois`, dans [tests/test_branches_jetables.py](https://github.com/theodubus/memory/blob/26d4438000/tests/test_branches_jetables.py) : sous `push:`, il passerait de `branches-ignore: ["proto/**"]` à `branches: ["main"]`. Réponds « oui pour la CI » dans la session suivante, pas ici.
