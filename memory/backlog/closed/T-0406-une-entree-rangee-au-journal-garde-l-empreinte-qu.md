<!-- socle: couche=backlog zone=publique -->
# T-0406 — Une entrée rangée au journal garde l'empreinte qu'elle avait

> statut : fait · origine : J-2026-12-24-AC · besoin : B-0536 · lu : backlog@022c8b3d · ref : ce commit

L'empreinte d'une entrée archivée se calcule sur ses titres remis à leur niveau d'avant ; celle qu'elle portait jusqu'ici une fois
rangée reste acceptée.

## Fait quand

- [x] L'empreinte d'une consigne est la même avant et après `socle archive`, titres du corps compris
- [x] Lever une consigne en la citant dans le titre de la décision, puis la ranger, dans le même commit, passe la CI ; refusé avant
- [x] Une citation écrite avec l'ancienne empreinte d'une entrée rangée passe encore
