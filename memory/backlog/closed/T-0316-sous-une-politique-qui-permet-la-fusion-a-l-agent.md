<!-- socle: couche=backlog zone=publique -->
# T-0316 — Sous une politique qui permet la fusion à l'agent, la garde mène à la fusion la pull request ouverte de la session d'avant au lieu de la renvoyer à l'humain

> statut : fait · origine : J-2026-12-19-J · besoin : B-0468 · lu : backlog@01482dd6 · ref : ce commit

Un commit. Le texte de l'étape `autre-branche-fusion`
(`engine/socle/templates/handoff-steps.md` et son pendant anglais), que la
garde imprime quand la politique permet la fusion à l'agent : une voie
que le hook avant outil laisse passer, au lieu de « si l'outil GitHub de
la session le peut ». La branche de la session part de la tête de
l'autre et se pousse telle quelle, avant tout commit : le clone a poussé
ce commit, et `gh api` fusionne la pull request de l'autre (son champ `sha`
la tête poussée), aux conditions de la fusion par l'agent ; puis la garde se
relance. Une ADR dit le choix, contre l'autre voie de chess (ouvrir sa
pull request, qui porte les commits de l'autre). Ni le hook ni le choix
des étapes ne changent ; sans la politique, le texte non plus. Une note
de version.

## Fait quand

- [x] Un test lit, dans le texte de l'étape imprimé sous une politique qui permet la fusion à l'agent, la poussée de la branche de la session à la tête de l'autre avant tout commit, puis la fusion par `gh api`, en français et en anglais (`test_sous_la_fusion_par_l_agent_l_etape_dit_une_voie_que_le_hook_laisse_passer`, `tests/test_passation.py`)
- [x] Un test voit le hook avant outil laisser passer la fusion par `gh api` de la pull request de l'autre session, dont la tête est celle que le clone vient de pousser (`test_la_tete_d_une_autre_session_poussee_par_ce_clone_sur_sa_branche_se_fusionne`, `tests/test_garde.py`)
