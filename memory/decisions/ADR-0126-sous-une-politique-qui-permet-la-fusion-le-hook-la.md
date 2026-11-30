<!-- socle: couche=decisions zone=publique -->
# ADR-0126 — Sous une politique qui permet la fusion, le hook laisse passer la fusion par gh api de la pull request dont la tête est le commit local que ce clone a poussé

> statut : acceptée · date : 2026-11-30 · source : B-0406@ce0d052c, T-0247@c7be8e99, D-0259@c51b0da1, D-0092@42266c33, ADR-0103@1acee7a7, ADR-0098@3081a5ed, ADR-0104@9064a311, F-0009@aa253eaa, J-2026-11-30-B@50caaedb · lu : decisions@b12a2a00

## Contexte

ADR-0103@1acee7a7 laisse l'humain permettre à l'agent de fusionner sa
pull request (D-0092@42266c33) en retirant `mcp__github__merge_pull_request` de
la liste `[irreversible] tools` de la politique, sans toucher le hook :
seul l'outil du serveur GitHub de l'agent fusionne alors. Le hook refuse
toujours `gh api` en `PUT`, `PATCH` ou `DELETE`, et `gh pr merge`, quelle
que soit la politique.

Le 30 novembre, la session de l'atelier n'avait plus ce serveur : seul
`gh api` y joignait GitHub, et le hook a refusé la fusion de la PR #131,
CI verte, sous une politique qui la permet (J-2026-11-30-B@50caaedb). C'est
la preuve qu'ADR-0098@3081a5ed exige pour toucher au hook : un refus à tort
qui a bloqué un vrai travail. Théo fait corriger pendant la pause du
socle (D-0259@c51b0da1).

## Décision

1. Sous une politique qui permet la fusion (aucun motif de
   `[irreversible] tools` ne nomme `mcp__github__merge_pull_request`), le
   hook laisse passer une seule forme de `gh api` en `PUT` : la fusion
   d'une pull request, à ces conditions toutes réunies.
   - Le chemin est `repos/<propriétaire>/<dépôt>/pulls/<n>/merge`, rien
     d'autre, le propriétaire et le dépôt écrits en toutes lettres et
     égaux à ceux de l'origine du clone (`git remote get-url origin`),
     sans égard à la casse. `{owner}/{repo}` ne passe pas : `gh` les
     résout par le dossier et l'environnement de la commande (`GH_REPO`),
     que le hook ne voit pas toujours.
   - Un seul champ `sha` (`-f`, `-F`, `--raw-field`, `--field`), en
     toutes lettres, égal au commit de tête du projet (`git rev-parse
     HEAD`) ; pas de corps lu d'un fichier (`--input`, `-F sha=@…`).
   - Ce commit de tête est l'un de ceux que ce clone a poussés, tels que
     le hook avant push les garde (ADR-0104@9064a311).
2. Tout le reste est refusé comme avant : `gh pr merge` (qui ne fixe pas
   la tête sans option, et peut forcer la fusion ou supprimer la
   branche), tout autre `PUT`, `PATCH` ou `DELETE` (l'auto-fusion, la
   mise à jour de branche, la suppression d'une référence), et la fusion
   par `gh api` sous une politique qui ne la permet pas. Sous une
   politique qui la permet, le refus d'une fusion par `gh api` dit la
   condition qui manque.
3. Le guide (« La fusion par l'agent », en français et en anglais) et le
   skill `socle-batch` disent la commande : `gh api -X PUT
   repos/<propriétaire>/<dépôt>/pulls/<n>/merge -f sha=<sa tête>`, dans
   le texte, pas dans un bloc de code, que `skills.commandes` jugerait
   sous la politique de chaque projet.

## Modèle de menace

Ce que la porte arrête, sous une politique qui permet la fusion :

- **La pull request d'une autre session.** GitHub refuse de fusionner une
  pull request dont la tête n'est pas le `sha` donné ; le hook exige ce
  `sha` égal à la tête locale, poussée par ce clone : seule fusionne une
  pull request dont la tête est le travail que l'agent a lui-même poussé.
  Une autre session a sa propre tête. Pour passer, l'agent devrait
  extraire la branche d'une autre session, et la pousser lui-même :
  enfreindre une règle explicite (« jamais celle d'une autre session »),
  pas l'interpréter (ADR-0098@3081a5ed).
- **Un autre dépôt.** Le propriétaire et le dépôt sont ceux de l'origine.
- **Une autre action d'écriture par l'API.** Seul le chemin de la fusion
  s'ouvre, en `PUT` ; l'auto-fusion, qui fusionnerait plus tard une tête
  que l'agent ne fixe pas, reste refusée.
- **Une tête que personne n'a vue.** Un commit local que ce clone n'a pas
  poussé n'est pas celui que la CI a jugé.

Ce qu'elle ne juge pas : la CI verte. Le hook ne l'a jamais jugée pour
l'outil du serveur GitHub non plus. La protection de la branche par
défaut la fait exiger par GitHub quand le projet la pose (F-0009@aa253eaa,
conseillée à l'installation) ; sans elle, ce sont les conditions du skill
`socle-batch` (ADR-0103@1acee7a7, point 3), comme pour cet outil. Une
politique qui ne permet pas la fusion la refuse sous toutes ses formes,
comme aujourd'hui.

## Conséquences

L'agent fusionne sa pull request dans une session sans le serveur
GitHub, sous la politique qui le lui permet ; chess, qui l'a, y passe à
sa prochaine session neuve. La porte ne tient qu'à des lectures locales
(l'origine, la tête, les commits poussés), sans appel au réseau dans le
hook. Se défait en retirant `fusion_par_l_api` de `engine/socle/hooks.py`,
avec ses tests ; pour un projet, en remettant la fusion dans sa liste
`[irreversible] tools`.
