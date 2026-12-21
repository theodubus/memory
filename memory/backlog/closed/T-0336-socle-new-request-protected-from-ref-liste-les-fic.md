<!-- socle: couche=backlog zone=publique -->
# T-0336 — socle new request --protected --from <ref> liste les fichiers protégés qu'une branche ou un commit de l'humain change, chacun avec son empreinte à cette référence

> statut : fait · origine : J-2026-12-21-AG · besoin : B-0483 · lu : backlog@837280e2 · ref : ce commit

Un commit. `--protected` ne voit que les changements non commités
(`lignes_d_empreinte`, `engine/socle/cli.py`) : chez chess, la ligne
d'empreinte d'un adaptateur que Théo avait commité depuis l'éditeur web
s'est écrite à la main. `--from <ref>`, une branche ou un commit, liste
les fichiers protégés qui diffèrent entre la tête et cette référence,
chacun avec son empreinte à la référence, celle que `protege.fichiers`
attendra une fois la référence fusionnée ; un fichier qu'elle supprime,
le mot du projet. Une référence illisible, ou qui ne change aucun fichier
protégé, est refusée en le disant. Les tests, les messages traduits,
l'aide, la note de version, française et anglaise.

## Fait quand

- [x] Un test commite un fichier protégé changé sur une autre branche et lit dans la demande que pose `--protected --from` sa ligne d'empreinte, celle que `protege.fichiers` attend après la fusion ; une référence sans fichier protégé changé est refusée
