<!-- socle: couche=backlog zone=publique -->
# L-0068 — Lot — la passation et les réveils : la reprise suit la garde, la pull request d'une autre session, le plafond de la semaine, les réveils d'un tour qui attend

> statut : fait · origine : J-2026-12-05-D · lu : backlog@a3551626 · après : L-0067, T-0255, T-0258, T-0264, T-0266 · utilisation-début : 1 %, 73 % · ref : ce commit · utilisation-fin : 11 %, 88 %

Le premier thème du travail prêt de JA-0006 que nomme J-2026-12-05-D :
la passation et les réveils. Ses six tâches changent la même reprise et
les mêmes fichiers : la garde (`engine/socle/handoff.py`, `cmd_handoff`
dans `engine/socle/cli.py`), les gabarits des skills `socle-handoff`,
`socle-resume` et `socle-batch`, la section du socle des gabarits
`AGENTS.md`, le gabarit de la politique et `FORMAT.md`. Le code de la
garde (T-0258, T-0264, T-0267) va à un sous-agent ; le texte des skills
et des gabarits d'`AGENTS.md` (T-0255, T-0266, T-0268) reste à
l'orchestrateur. Une clé de politique nouvelle, lue par d'autres parties :
revue adversariale.

T-0268 sort du lot : elle attend la réponse de Théo à D-0265, qu'il
donnera dans la session suivante (J-2026-12-05-G), et rejoint le lot
suivant. T-0267 en sort aussi : le sous-agent l'a arrêtée, parce
qu'imprimer une étape de plus change la valeur attendue d'un test
existant, qu'une demande doit d'abord autoriser.

## Revues

### Passe 1 — 2026-12-05

Commits : 9a2cdf7d..bde4010b

- Bloquant : la garde de la reprise (`--ref`, `--head`) attribuait à « la session d'avant » une branche partie de sa tête (T-0264)
- Bloquant : la pull request d'une autre session se fusionnait sur la seule CI verte, et restait « celle de la session d'avant » (T-0266, D-0174)
- Bloquant : la seconde voie ne gardait pas `prune-branches` après la fusion de l'autre pull request (T-0266)
- Bloquant : au réveil qui ne reprend pas, le réveil restant restait sans rien à reprendre (T-0255)
- Bloquant : chaque tour qui agit armait ses réveils, deux appels par échange que D-0235 avait retirés (T-0255)
- Ouvre : rien
