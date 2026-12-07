<!-- socle: couche=demandes zone=publique -->
# D-0282 — La preuve de T-0265 : Théo pose la clé de la fenêtre de compactage dans les réglages de Claude Code de ce dépôt, ou l'agent code d'abord ?

> date : 2026-12-07 · forme : séance

## Question posée

T-0265 doit faire écrire par l'installeur, dans les réglages de Claude Code de chaque projet, une fenêtre de compactage automatique d'un million de jetons ; avant de la coder, il faut vérifier qu'une session neuve suit cette clé quand elle est dans les réglages du projet, que seul Théo écrit. Proposé : Théo ajoute la clé `modelSettings."claude-opus-5-5".autoCompactWindow = 1000000` dans les réglages de Claude Code de ce dépôt, sur la branche de la session, avant la fusion de la pull request du lot ; la session neuve suivante lit son seuil (`get_session`) : la preuve, T-0265 au lot d'après. Autre voie : coder T-0265 sans preuve, l'installeur posant la clé ici sur une demande, le code retiré si elle ne vaut pas. Réponses : « je pose la clé » ou « code d'abord ».
