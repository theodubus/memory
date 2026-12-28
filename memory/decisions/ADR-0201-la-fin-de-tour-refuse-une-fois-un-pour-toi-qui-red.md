<!-- socle: couche=decisions zone=publique -->
# ADR-0201 — La fin de tour refuse une fois un « Pour toi » qui redonne un défaut du socle déjà reçu (amende ADR-0197)

> statut : acceptée · date : 2026-12-28 · source : B-0549@f4394529, T-0421@02905a99, ADR-0197@fa713f72, J-2026-12-28-B@44507d99 · lu : decisions@d160de77

## Contexte

L'état retire de ce qui revient à l'humain un défaut du socle que le dépôt du socle a reçu (ADR-0197@fa713f72). Chez chess, deux sessions de
suite le lui ont pourtant redemandé (issue 234) : l'agent recopiait une ligne du chantier actif écrite avant l'envoi, et l'état du démarrage,
calculé avant de se placer sur la passation, était celui d'avant.

## Décision

1. **La fin de tour compare « Pour toi : » aux défauts reçus**, par la fonction de l'état. Un défaut noté, pas encore clos, que ce texte
   cite et dont la marque existe relance le tour une fois : la raison nomme l'issue et donne la commande qui le clôt. Au second essai, le
   tour finit, et l'humain le lit dans le message du hook.
2. **Le réseau ne se lit que si « Pour toi : » cite un tel défaut.** Sans réponse en cinq secondes, le message passe.
3. **L'identifiant se lit nu, collé au nom du projet, ou dans le titre que porte le lien d'une issue** ; pas dans le texte de ce lien, qui
   peut en citer d'autres, ni collé au nom d'un autre projet.
4. **La garde de la reprise fait relancer l'état** une fois la passation retirée et poussée, si la tête n'est plus celle du démarrage. La
   consigne est dans le texte du premier commit, sous sa condition écrite, et non dans une étape de plus choisie par le moteur : celle-ci
   aurait changé ce qu'attendent les tests qui lisent la liste des étapes d'une session en retard.

Écarté : clore le défaut sans l'agent, le hook ne faisant que juger.

## Conséquences

Un tour qui cite un défaut à envoyer attend le réseau, cinq secondes au plus. Une session reprise lit l'état une fois de plus. Se défait en
retirant `defects.redonnes` et son appel dans `exiger_recap`, et la phrase de l'étape.
