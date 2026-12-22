# La mise à jour de JustCook du 22 décembre 2026, son compte rendu

Théo a mené la mise à jour par le prompt de l'atelier
(`docs/fabrication/justcook/prompt-mise-a-jour.md`), puis a collé ce compte
rendu dans la conversation de l'atelier le 22 décembre (J-2026-12-22-L). Le
texte est celui de JustCook, tel quel, dans un bloc : ses chemins et ses
identifiants sont ceux de JustCook, que l'atelier ne lit pas.

````text
La mise à jour du socle est prête dans la pull request #12, qui remplace la #11 ; il manque ta réponse à D-0038.

• CI : l'étape Java qui bloquait la #11 est maintenant sautée. L'exécution tourne encore et finira rouge tant que tu n'as pas validé. Rejoués sur un clone propre, les contrôles du socle ne refusent que les fichiers protégés en attente.
• D-0036 : c'était bien l'option 2, et ta réponse est consignée mot pour mot.
• Pas encore poussé : quatre skills de plus de 8 000 octets et la clé à 10 000. Le hook refuse de relever un plafond avant ta réponse, donc ils attendent dans cette session.
• Tes consignes : les onze sont dans le fichier des consignes, avec leur texte vérifié contre le journal.

Ce qui a perdu son sens dans le backlog

• « Après la phase N » est devenu une liste figée, jusqu'à 48 identifiants. J'ai raccourci les quatre entrées que le socle refusait, sans changer l'ordre ; douze autres restent longues.
• Critères ignorés : 47 besoins et les 5 jalons ont leurs critères sous un titre que le socle ne lit pas. Un besoin pourrait donc se fermer sans qu'ils soient vérifiés.
• B-0020 et B-0021 (adapter le socle à Kotlin, squelette de l'app) s'attendent l'un l'autre.
• B-0012 (protéger les cas d'essai) est en partie déjà fait, et son texte dit le contraire.
• Hors de tout jalon : tes quatre objectifs (B-0001 à B-0004), et B-0073 (variantes d'un aliment), dont dépend pourtant la phase 1.

À savoir

• Une fois la mise à jour en place, l'agent programmera lui-même la session suivante à la fin d'un lot. Si tu préfères les ouvrir toi-même, dis-le.
• Trois réglages facultatifs apparaissent en commentaire dans le modèle de politique, que toi seul modifies : fusion par l'agent, suppression de ses branches, et plafond d'usage hebdomadaire des sessions programmées (week_ceiling, 75 % par défaut).
COMPTE RENDU — mise à jour du socle, JustCook, 22/12
mise à jour : moteur 0.2.0 (sans notes de version) → 0.2.0 (dernière note 2026-12-22-b)
Socle au commit 9282040 ; adaptateurs python-pytest puis kotlin. PR 12, remplace la 11.

NOTES : 63 reçues en entier, 178 par leur titre.
- 12-21-l, 12-07-p : réglages de Claude Code, dans D-0038
- 11-27-a : plafond des skills 8000 → 10000, dans D-0038
- 11-25-e, 11-26-k : 11 consignes migrées, budget 24000
- 11-13-a, 11-25-e : chantier actif réduit, budget 6000 → 1600 ; plus de « !! coupé »
- 11-16-f, 11-17-c : backlog converti et relu ; 5 jalons, ni tâche ni lot
- 11-10-b, 11-14-b, 11-14-c : demande poussée d'abord, notes nommées dans le commit
- 12-14-h : fuseau demandé à Théo
- 11-22-e, 12-05-d, 11-24-c : politique, plafond de la semaine et sessions programmées dits à Théo
- les autres : rien à faire aujourd'hui (règles pour les prochains lots, ou cas absents du projet)

FICHIERS PROTÉGÉS : 93, tous cités par D-0038
- 81 du moteur, le verrou, l'adaptateur Kotlin, 2 workflows, les réglages de Claude Code, 7 skills
- 89 poussés ; 4 en attente : skills batch, handoff, request, resume
- politique et adaptateur Python inchangés

REFUS DES HOOKS : 5
1. cat … > "$R" : chemin dans une variable. Récrit en toutes lettres.
2. git push origin claude/gifted-goodall-gquy1n (demande seule) : memoire.formes, memoire.budgets, cliquet.garde-fous. Les deux derniers viennent de moi : garde-fous modifiés avant ce push.
3. Même push, mise à jour entière : cliquet.garde-fous, la clé à 10000.
4. git restore --staged . : remise en état de fichiers protégés.
5. git restore --source=HEAD --staged --worktree -- .claude/skills/socle-request/SKILL.md : fichier cité par une demande en attente.

CE QUI A GÊNÉ
- Un projet resté au plafond de 8000 ne peut pas pousser toute la mise à jour avant la réponse : sans la clé, memoire.budgets refuse 4 skills ; avec elle, cliquet.garde-fous refuse le push.
- La conversion crée des copies que docs.copie refuse : deux besoins après le même jalon reçoivent la même longue ligne (B-0041/B-0044, B-0052/B-0054).
- Le hook avant push compare à main : un besoin déjà poussé sur la branche, à l'ancienne forme, passe pour nouveau et bloque la demande seule (B-0076, migré d'abord).
- Ce hook lit les garde-fous de l'arbre, pas ceux du commit poussé.
- « Critères d'acceptation » n'est ni converti ni signalé, et le moteur ne le lit pas (47 besoins, 5 jalons).
- AGENTS.md dépassait son budget de 233 octets, la section du socle ayant grossi de 1186 ; part du projet resserrée.
````

## Ce que l'atelier a vérifié

- Les 93 fichiers protégés sont, par genre et par nombre, ceux que donne la
  même mise à jour rejouée sur un projet jetable : 81 du moteur, son verrou,
  l'adaptateur `kotlin`, deux workflows, les réglages de Claude Code et sept
  skills. Leur contenu chez JustCook n'est pas lu.
- « Critères d'acceptation » n'a jamais été un titre du socle : les moteurs
  du 2 et du 10 novembre lisaient « Fait quand ». Ces critères n'étaient
  donc pas lus avant la mise à jour non plus ; elle ne les a pas perdus.

## Le tri

Fait le 22 décembre (J-2026-12-22-P), avec le défaut que Théo a ajouté
(J-2026-12-22-M). Trois besoins entrent : la description d'une pull request
que l'agent ne peut pas corriger (B-0495), les garde-fous que le hook avant
push lit dans l'arbre (B-0496), et l'assouplissement qui ne se pousse pas
sous une demande en attente (B-0497). Le reste tient à la conversion d'une
très vieille version, ou est déjà réglé chez JustCook ; le journal dit
chaque raison.
