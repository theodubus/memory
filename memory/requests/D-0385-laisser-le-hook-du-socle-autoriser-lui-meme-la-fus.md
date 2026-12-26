<!-- socle: couche=demandes zone=publique -->
# D-0385 — Laisser le hook du socle autoriser lui-même la fusion de sa pull request par l'agent, une fois la CI lue verte, à la place du juge de Claude Code

> date : 2026-12-26

## Décision demandée

Laisser le hook du socle répondre « autorisé » pour une seule commande, la fusion par l'agent de sa propre pull request, quand il a lu que sa CI est verte.

## Contexte

**Le projet.** Le socle est l'outil que ce dépôt fabrique : il donne à un agent d'IA une mémoire, des contrôles et un suivi, dans chacun de tes projets de code (chess, turtle_survival, JustCook, Alarme et ce dépôt).

**Le chantier.** Depuis novembre, l'agent fusionne lui-même ses pull requests là où tu l'as permis dans la politique du projet, le fichier que toi seul modifies. Le but est qu'il avance sans toi, la nuit surtout, dans des sessions qu'il programme. Le 23 décembre, tu as redit que tu attendais qu'il fusionne lui-même, ou que cela se fasse seul.

**La question.** Claude Code refuse encore parfois cette fusion quand tu n'as rien écrit dans la session. turtle_survival vient de le signaler, deux fois sur deux pull requests ; ici, trois fois du 23 au 24 décembre. La session s'arrête alors jusqu'à ton retour.

Deux gardiens jugent chaque commande de l'agent. Le premier est le hook du socle, un contrôle écrit dans le dépôt : il vérifie que la fusion vise ton dépôt et un commit que l'agent a poussé. Le second est le juge automatique de Claude Code, un modèle qui lit la conversation. Il ne lit pas ta politique, et bloque par défaut la fusion d'une pull request qu'aucun humain n'a approuvée ; il laisse pourtant passer la même commande d'autres fois.

Trois autres voies sont fermées. L'autorisation que l'installeur du socle écrit dans les réglages du projet n'est pas lue en session cloud. Tes réglages personnels non plus. La fusion automatique de GitHub, essayée le 23 décembre, a été refusée de la même façon.

Reste celle-ci : un hook peut répondre « autorisé », et le juge de Claude Code n'est alors plus consulté. Le hook ne le ferait que pour cette commande, si tout ceci est vrai :

- ta politique permet la fusion à l'agent ;
- la pull request est dans ton dépôt, et sa tête est un commit que l'agent a poussé lui-même ;
- GitHub dit tous les contrôles de ce commit finis et réussis, ce que le hook ne vérifie pas aujourd'hui.

Si une seule condition manque, ou si GitHub ne répond pas, le hook se tait et Claude Code juge comme aujourd'hui.

## Éléments cités

- B-0544@d9f8bddf — le besoin ouvert aujourd'hui sur ce refus, avec ce que dit la documentation de Claude Code
- ADR-0166@011a5b4e — la décision du 22 décembre qui a posé l'autorisation dans les réglages, et gardé cette voie en réserve

## Où regarder

- [Ce que le hook vérifie aujourd'hui avant une fusion](https://github.com/theodubus/memory/blob/3fc8f55d8ea8db06b4a2ec41b3ce74dcde0cbebd/engine/socle/hooks.py#L2229-L2256) : la CI n'y est pas.
- [L'issue de turtle_survival](https://github.com/theodubus/memory/issues/224) : les deux refus, mot pour mot.

## Options

- **Valider** (recommandée). Effort : un lot court, puis un essai sur la prochaine fusion d'une session programmée. Risque : c'est un garde-fou de moins, celui de Claude Code ne regarde plus cette commande. La revue du code par l'agent, qu'aucun contrôle ne vérifie, n'aurait plus que lui pour témoin. Dans ce dépôt-ci, l'agent écrit aussi le code du hook ; dans tes autres projets, ce code est protégé. Réversible : retirer ces lignes, ou rendre la fusion à l'humain dans la politique d'un projet.
- **Refuser.** Aucun effort. La fusion refusée continue de t'attendre : Claude Code te la soumet, un geste suffit. Aucun risque nouveau.

## Conséquences

- **Si tu valides** : l'agent écrit ce que ce changement arrête et laisse passer, le code et ses tests, puis essaie. Si l'essai échoue, il retire tout. S'il réussit, tes projets le reçoivent à leur prochaine mise à jour, là seulement où tu permets déjà la fusion.
- **Si tu refuses** : le besoin se ferme, et l'agent annonce dès le début d'un lot que la fusion peut te revenir.
- **Sans réponse** : rien ne change, une session programmée peut s'arrêter sur une fusion.

## Recommandation

Valider, parce que le juge de Claude Code ne protège pas ici de façon fiable, il dit oui ou non à la même commande, et que le hook vérifierait en échange la CI.

Vérifié : les refus, dans deux dépôts ; que les hooks tournent en session cloud ; que la documentation de Claude Code dit qu'un « autorisé » rendu par un hook des réglages peut éviter son juge.

Supposé : que ce soit vrai aussi dans une session programmée. L'essai le dira.

## Réponses possibles

- `valider` — le hook autorise cette seule commande, sous ces conditions ; l'agent l'essaie et te dit le résultat
- `refuser` — rien ne change : une fusion que Claude Code refuse te revient
- `contexte-insuffisant` — la demande revient à l'agent, qui la réécrit en une demande qui la remplace.
