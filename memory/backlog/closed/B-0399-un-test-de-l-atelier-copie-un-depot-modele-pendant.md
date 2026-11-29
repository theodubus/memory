<!-- socle: couche=backlog zone=publique -->
# B-0399 — Un test de l'atelier copie un dépôt modèle pendant que la maintenance automatique de git y écrit : la CI échoue au hasard

> statut : fait · origine : J-2026-11-29-T · lu : backlog@dfc70941 · ref : ce commit

Vu en CI le 29 novembre, sur l'exécution de la pull request de
`60967e37` (run 46273211277), qui ne changeait que la mémoire : le test
`test_hors_d_une_fusion_la_base_est_celle_de_la_branche` de
`tests/test_commits_hors_du_hook_avant_commit.py` échoue sur
`shutil.Error`, `.git/objects/maintenance.lock` disparu pendant la copie
du dépôt modèle. L'exécution du push, sur le même commit, est verte.
Après le commit de `setUpClass`, git lance sa maintenance automatique en
arrière-plan ; elle pose et retire ce verrou pendant que `setUp` copie le
dépôt. L'auto-test du socle coupe déjà cette maintenance
(`engine/socle/selftest.py`, `gc.auto` et `maintenance.auto`), pas les
dépôts modèles des tests. Un échec au hasard arrête la fusion par
l'agent et coûte une CI de plus. D'autres modules copient un dépôt
modèle de la même façon : `tests/test_hooks.py`,
`tests/test_installeur.py`, `tests/test_notes_de_version.py`,
`tests/test_skills_amont.py`.

## Satisfait quand

- [x] aucun test de l'atelier ne copie un dépôt où la maintenance automatique de git peut écrire pendant la copie
