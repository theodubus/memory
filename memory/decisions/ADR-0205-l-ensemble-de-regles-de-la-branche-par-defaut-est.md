<!-- socle: couche=decisions zone=publique -->
# ADR-0205 — L'ensemble de règles de la branche par défaut est un fichier du projet, .socle/ruleset.json, que l'installeur pose et que l'humain importe

> statut : acceptée · date : 2026-12-29 · source : B-0557@8b9efff2, T-0430@772c5463, ADR-0190@0ca6ba8d · lu : decisions@b0a4b358

## Contexte

Protéger la branche par défaut demandait à l'humain de créer un ensemble de règles, d'y viser la branche, d'y chercher la CI par son nom exact, puis
de cocher deux refus (B-0557). L'agent ne peut pas le faire : l'application GitHub de Claude n'a que la lecture de ces réglages. GitHub importe un
ensemble de règles d'un fichier JSON (« New ruleset », « Import a ruleset »). Restait à dire où vit ce fichier.

## Décision

1. **Un fichier du projet, `.socle/ruleset.json`**, que l'installeur écrit à l'installation et récrit à chaque mise à jour. Il porte ce que l'API de
   GitHub reçoit, et rien d'autre : la branche `~DEFAULT_BRANCH`, la CI exigée, le push forcé et la suppression refusés, personne qui passe outre.
2. **Le nom de la CI est celui du travail que l'installeur vient de poser**, donc celui que le projet avait déjà quand il est gardé : un nom qu'aucun
   travail ne porte bloquerait toute fusion. Elle ne peut venir que de GitHub Actions (application 15368, lue sur les contrôles de ce dépôt).
3. **Pas de « branche à jour avant de fusionner »** (`strict_required_status_checks_policy` à faux) : l'ancienne étape ne le demandait pas.
4. **L'installeur, l'état et le guide donnent le fichier**, avec la page où le télécharger ; l'état n'en parle que si le projet l'a.
5. **Le fichier n'est pas protégé.** Le socle ne le lit pas, et il ne garde rien tant qu'il n'est pas importé.

Écartés : un fichier unique dans le dépôt public du socle, qui ne connaît ni la langue du projet ni un nom de CI gardé ; une commande qui l'imprime,
hors de portée d'un humain sans terminal ; l'exiger par une pull request obligatoire, que l'ancienne étape ne demandait pas et que la CI exigée impose
déjà en pratique.

## Modèle de menace

Le fichier est écrit par l'installeur dans un dépôt où l'agent commite. **Un fichier affaibli avant l'import**, par erreur ou par une fusion mal
résolue : GitHub montre ses règles avant « Create », et l'état relit ensuite celles que GitHub applique ; une CI non exigée, un push forcé ou une suppression
permis y redeviennent une action de l'humain. **Un nom de CI devenu faux** : la mise à jour garde le nom en place, dans le workflow et ici. **Ce qui
reste** : une règle d'exception ajoutée au fichier, que l'état ne lit pas, et que seul l'écran d'import montre.

## Conséquences

Un fichier de plus dans chaque projet, sans effet sur une branche déjà protégée. Que GitHub accepte ce fichier à l'import n'a pas été essayé : le format suit la
documentation de son API, et B-0557 reste ouvert jusqu'à ce que ce soit vu sur un dépôt de Théo. Se défait en retirant `regles_de_la_branche` de
l'installeur, `page_des_regles` de l'état et leurs tests ; le fichier posé se supprime sans rien casser.
