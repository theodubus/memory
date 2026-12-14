<!-- socle: couche=backlog zone=publique -->
# B-0437 — La garde refuse la reprise d'un clone en retard sur sa branche quand la passation de ce clone a été réécrite depuis : « pas poussée » sur un commit que l'origine porte

> statut : fait · origine : J-2026-12-14-A · priorité : haute · lu : backlog@929a2f7e · ref : ce commit

Le retour 1 de chess du 14 décembre (J-2026-12-14-A), vu quatre fois du
8 au 10 décembre : une session programmée, dont le clone est parti d'un
commit ancien de sa branche, voit la garde refuser sa reprise, « la
passation de ce clone, écrite à <heure>, n'est pas poussée : aucune
branche de origin ne la porte ; pousser, puis relancer ». La tête locale
était chaque fois un ancêtre strict de `origin/<branche>`, l'arbre
propre : rien à pousser. À la lettre de `socle-handoff` (« refusée, la
session ne fait rien d'autre que le dire »), la chaîne programmée
s'arrête sur un refus faux ; chess l'a passée par `git merge --ff-only
origin/<branche>`, puis la garde a accepté.

Vérifié : `_locale` (`engine/socle/handoff.py`) juge poussée la
passation du clone si son estampille est dans `connues`, qui ne lit que
la passation au bout de chaque branche distante et celles qu'un commit
a retirées (`_retraits`, `--diff-filter=D`). Une passation réécrite par
`handoff write` (un nouveau commit qui la modifie) n'est ni l'une ni
l'autre : poussée, elle passe pour ne pas l'être.

## Modèle de menace

La vérification locale garde la session qui part : sa passation et ce
qui la suit doivent être sur l'origine, d'où seule la session neuve
repart. Elle ne garde pas la session qui reprend, que juge le reste de la
garde (la passation la plus récente de l'origine, sa reprise, ses
commits). Un clone dont le commit qui a écrit sa passation est sur une
branche de l'origine n'a rien perdu : la tenir pour poussée ne laisse
rien partir, et la garde juge la reprise comme avant. Une passation
locale qu'aucune branche de l'origine ne porte reste refusée.

## Satisfait quand

- [x] Un clone en retard sur sa branche, dont la passation a été poussée puis réécrite sur l'origine, voit la garde juger la passation la plus récente de l'origine, sans le refus « pas poussée »
- [x] Une passation commitée qu'aucune branche de l'origine ne porte est refusée comme avant
