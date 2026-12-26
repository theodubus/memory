<!-- socle: couche=demandes zone=publique -->
# D-0386 — Rouvrir le hook pour un seul refus à tort : la fusion d'une pull request quand l'agent a déjà un commit d'avance

> date : 2026-12-26

## Décision demandée

Corriger dans le hook un seul refus à tort : celui de la fusion d'une pull request quand l'agent a déjà commencé le travail suivant.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi, dans chacun de tes projets de code. Un de ses garde-fous, le hook, juge chaque commande de l'agent avant qu'elle parte.

**Le chantier.** Le 20 novembre, tu as déclaré ce hook terminé : il ne change plus que pour un refus à tort qui bloque un vrai travail, ou pour un contournement vraiment écrit par un agent. Tu voulais la garantie de ne plus tourner en rond. Le 24 décembre, tu as gardé cette règle pour un autre refus à tort.

**La question.** chess a compté ses refus sur vingt et un lots, et tu as envoyé son relevé. L'un d'eux n'est jamais juste et vient d'une règle du socle lui-même, d'où cette question.

Quand un lot est prêt, l'agent ouvre sa pull request et attend la CI. Le socle lui demande de continuer à travailler pendant ce temps. Quand la CI est verte, il a donc souvent un commit de plus chez lui. Le hook exige que le commit à fusionner soit son dernier commit à lui : il refuse. L'agent s'en sort à l'appel suivant, en changeant de forme. C'est arrivé huit fois sur vingt et un lots, à chaque fois à tort.

Le changement : le commit à fusionner devrait être la tête d'une branche que l'agent a poussée depuis ce dépôt, et non plus forcément son dernier commit. Tout le reste de la règle demeure : ta politique, ton dépôt, et GitHub qui ne fusionne que la pull request dont la tête est exactement ce commit. Aucun test existant ne change.

Les trois autres refus du relevé ne touchent pas au hook : le premier, l'exemple donné passe déjà ici ; le deuxième se règle par une ligne d'instructions ; le troisième est celui que tu as tranché le 24.

## Éléments cités

- B-0545@b5508377 — le besoin ouvert aujourd'hui sur ce refus, avec le compte de chess
- ADR-0098@3081a5ed — ta règle du 20 novembre : le hook est terminé, sauf preuve d'un refus qui bloque

## Où regarder

- [Le relevé de chess](https://github.com/theodubus/memory/issues/226) : la quatrième ligne du tableau, « fusion par `gh api` refusée ».
- [La règle à changer](https://github.com/theodubus/memory/blob/3fc8f55d8ea8db06b4a2ec41b3ce74dcde0cbebd/engine/socle/hooks.py#L2249-L2255) : les deux conditions sur le commit, la première part, la seconde reste.

## Options

- **Valider** (recommandée). Effort : quelques lignes et leurs tests, un lot court. Risque : faible, une pull request que l'agent a poussée puis dépassée peut fusionner, si elle est verte. Réversible : les lignes reviennent.
- **Refuser.** Aucun effort. L'agent perd un appel à chaque fois, huit en vingt et un lots chez chess ; rien n'est bloqué. Réversible.

## Conséquences

- **Si tu valides** : ce seul refus est corrigé, et la règle du 20 novembre reste entière pour tout le reste.
- **Si tu refuses** : le besoin se ferme, et ce refus ne te sera plus soumis sans fait nouveau.
- **Sans réponse** : rien ne change, rien d'autre n'attend.

## Recommandation

Valider : ce refus contredit ce que le socle demande à l'agent, et le corriger n'ouvre rien d'autre.

Vérifié : le code refuse bien ce cas ; le commit poussé est déjà gardé par le hook, qui n'a rien de nouveau à lire.

Supposé : que le compte de chess soit juste ; ses commandes n'ont pas été relues ici.

## Réponses possibles

- `valider` — le hook accepte la fusion de tout commit que l'agent a poussé en tête d'une branche ; rien d'autre n'y change
- `refuser` — le hook reste tel quel, et le sujet se ferme
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
