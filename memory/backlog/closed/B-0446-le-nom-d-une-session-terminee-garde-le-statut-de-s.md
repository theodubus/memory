<!-- socle: couche=backlog zone=publique -->
# B-0446 — Le nom d'une session terminée garde le statut de son dernier tour : ✋ ou ▶️ restent quand une session suivante a repris le projet

> statut : fait · origine : J-2026-12-14-Y · lu : backlog@283347b6 · ref : J-2026-12-15-L

Chaque session ne renomme qu'elle-même, à la fin de ses tours (B-0442).
Une session qui finit en attendant l'humain garde ✋, au prompt à copier
« reprends dans une session neuve » par exemple, et ce ✋ devient faux
dès qu'une session suivante a repris le projet ; aucune autre ne le
corrige. Théo l'a relevé sur la première session nommée ainsi, et chess
le fait déjà : renommer les anciennes sessions terminées du même projet,
sur le compte.

La spécification, tirée de l'échange avec Théo (J-2026-12-14-Y) : une
session du projet passe à ✅ les sessions terminées de ce même projet
dont le nom dit encore ✋ ou ▶️, en ne changeant que le signe.
Candidates : non archivées, `status_bucket` à `completed`, aucune tâche
programmée qui les vise, autres qu'elle-même, et dont le nom commence
par ✋ ou ▶️ et porte « · <dépôt> · » ; chacune n'est renommée qu'une
fois son dépôt vérifié (`session_context.sources` de `get_session`),
le nom ne servant qu'au premier tri, sans appel. Une session au nom
ancien n'est pas trouvée. Chaque compte ne renomme que ses sessions :
celles d'un autre compte le sont à la prochaine session ouverte sur
lui ; Théo l'accepte. Le moment, sa place et ses octets se fixent avant
la tâche (D-0289).

## Satisfait quand

- [x] Après la reprise d'un projet, les sessions terminées de ce projet sur le compte ne disent plus ✋ ni ▶️, et une session d'un autre projet, ou qu'une tâche programmée vise, garde son nom
