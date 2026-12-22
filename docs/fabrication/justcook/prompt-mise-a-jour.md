# La mise à jour de JustCook, depuis le moteur du 10 novembre

JustCook, le premier pilote (B-0104), tourne sur le moteur du 10 novembre
2026 : sans notes de version, sans le skill `socle-update`, avec des lots
et des jalons sous leur première forme (un champ `forme`). Théo veut le
mettre à jour le 22 décembre (J-2026-12-22-H). chess et turtle_survival,
qui ont le skill, se mettent à jour par « mets à jour le socle » (D-0337) ;
JustCook a besoin d'un prompt, une seule fois.

## L'essai, sur un projet jetable

JustCook n'est pas lu (C-0011@2c259378). Le 22 décembre, un projet jetable
monté comme lui, d'après son retour du 8 novembre (J-2026-11-08-S), a été
installé par le moteur de bfd9e2b6, avec les adaptateurs `python-pytest` et
`kotlin`, puis mis à jour par celui de 6379bbca, l'outil Gradle remplacé
par un script vide :

- le backlog se convertit seul : un lot et un jalon renumérotés, une tâche
  par besoin que le lot attendait, l'ancien numéro résolu ;
- un seul blocage, `memoire.budgets` : quatre skills du socle dépassent les
  8 000 octets des garde-fous d'alors, et `memory/directives.md` n'y a
  aucun budget ;
- les deux budgets repris, et la demande nommant la clé qui s'assouplit, la
  demande se commite et se pousse seule, puis les fichiers de la mise à
  jour, et les contrôles de la CI passent.

Ce que l'essai ne montre pas : l'état réel de JustCook, ses copies
d'adaptateurs, sa politique, ses étapes Gradle.

## Ce que la session de JustCook a trouvé

Le 22 décembre, elle s'est arrêtée avant l'installeur (J-2026-12-22-I) : le
`main` de JustCook a encore le socle 0.1.0, et le moteur du 10 novembre n'est
que sur sa pull request 11, ouverte par une autre session et bloquée par sa
propre CI. La marche conseillée : partir de la tête de la 11 sur une branche
neuve, mettre à jour, et ouvrir une pull request qui la remplace. Rejouée de
même sur un projet jetable, elle passe contre `main` avec une seule demande
nouvelle.

## Le prompt

À coller dans une session neuve, ouverte sur JustCook seul.

```text
Mets à jour le socle de ce projet. Il date du 10 novembre et n'a pas encore le skill de mise à jour.

1. Complète le clone s'il est superficiel (`git fetch --unshallow`), puis clone le socle hors du projet, sans l'ajouter à la session : `git clone --depth 1 https://github.com/theodubus/socle /tmp/socle`
2. Lis en entier /tmp/socle/socle/templates/skills/socle-update/SKILL.md et suis ses étapes, avec les précisions qui suivent.
3. À l'installeur, nomme par `--adapter` tous les adaptateurs que le projet a déjà, le principal d'abord (sans doute `python-pytest` puis `kotlin` : vérifie dans `.socle/`).
4. Le contrôle `memoire.budgets` va échouer. Ne raccourcis aucun skill et ne relance pas avec `--adoption`. Dans la section `[budgets]` de `.socle/guardrails.toml`, passe `".claude/skills/*/SKILL.md"` à `{ max_bytes = 10000 }` et ajoute `"memory/directives.md" = { max_bytes = 24000 }`.
5. Une seule demande pour toute la mise à jour. Elle cite chaque fichier protégé changé avec son empreinte, et dit que la clé `budgets.".claude/skills/*/SKILL.md".max_bytes` passe de 8000 à 10000.
6. Relis le backlog converti en besoins, tâches, lots et jalons, et signale-moi ce qui a perdu son sens.
7. L'installeur imprime toutes les notes de version. Applique celles qui valent encore pour ce projet, dont le passage de mes consignes dans `memory/directives.md`, avec leur texte exact.
8. Ne commence aucun autre travail, ni revue de cap ni lot. Si quelque chose ne se passe pas comme prévu, arrête-toi et dis-le-moi.

Finis par le compte rendu que demande le skill, dans un bloc à copier.
```
