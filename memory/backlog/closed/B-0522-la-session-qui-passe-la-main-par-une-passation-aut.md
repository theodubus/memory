<!-- socle: couche=backlog zone=publique -->
# B-0522 — La session qui passe la main par une passation automatique n'est pas archivée par la suivante, un signe de travail non poussé la retenant à tort

> statut : fait · origine : J-2026-12-23-AT · lu : backlog@02573b67 · ref : J-2026-12-24-K

Théo l'a vu lui-même (J-2026-12-23-AT) : la session qui avait écrit la passation, terminée et passée à ✅, n'a pas été
archivée par celle qu'elle avait programmée. L'étape de la garde écarte une session dont la plateforme dit
`unpushed_work`, et ne l'archive quand même que si le lot remis est clos. Une passation au milieu d'un lot, le cas
courant, n'y répond jamais.

Le signe était faux, ou périmé. La branche de la session était propre et entièrement poussée ; il n'y restait que des
brouillons sur trois branches locales, supprimées dans son dernier geste, après la passation. La session du
J-2026-12-23-AT l'a porté aussi : lu vrai à 22 h 26 UTC, tout étant poussé, puis faux à 22 h 34, sans autre geste que
deux commits de mémoire poussés entre les deux. Il est donc relu, mais en retard ; quand, ce n'est pas établi. Une session
finie juste après un envoi peut le garder vrai, plus rien ne le faisant relire.

Or la passation que la garde accepte est la preuve cherchée : `socle-handoff` la fait commiter en dernier, tout le
travail rangé et poussé avant elle.

Second cas, déjà vu par Théo (J-2026-12-23-AU) : la session d'avant a fini, sa passation est prête, elle dit à l'humain
qu'il peut continuer dans la suivante, mais elle attend encore un travail (une CI, une commande, un réveil). Elle passe
alors pour une session qui travaille, ou qu'une tâche programmée vise, et reste dans la liste. Cette attente n'est
plus la sienne : la passation dit ce qui attend, et la session qui reprend le relit elle-même.

## Satisfait quand

- [x] Après une passation automatique, au milieu d'un lot ou non, la session qui l'a écrite n'est plus dans la liste de l'humain une fois la suivante partie, sans qu'il le demande
- [x] De même quand celle qui a passé la main attendait encore un travail : la suivante reprend cette attente, et rien de ce qui n'était pas poussé ne se perd
