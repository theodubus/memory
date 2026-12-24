<!-- socle: couche=backlog zone=publique -->
# B-0188 — Peser avec Théo le pour et le contre d'issues GitHub à côté du backlog : boîte de réception des retours, vitrine

> statut : fait · origine : J-2026-11-12-B · ref : D-0198, D-0379 · priorité : basse · lu : backlog@01328a97 · après : B-0323 · réserve : après JA-0006, de priorité basse (D-0198) · trié : L-0121

Théo demande, le 12 novembre, s'il serait pertinent à terme de remplacer
le backlog par des issues. La session répond que non : en fichiers, le
backlog se vérifie sans réseau, voyage avec le code et ne dépend ni de
l'agent ni de l'hébergeur ; mais des issues pourraient servir à côté.
Théo, mot pour mot : « Bon met pas au backlog de le mettre en place pour
les issue, mais de peser avec l'humain le pour et le contre (pas de
remplacer la backlog par des issues, mais d'ajouter comme boite de
réception des retours et vitrine) » et « Non prioritaire ».

À peser avec lui, sans rien mettre en place : des issues comme boîte de
réception des retours des projets équipés, aujourd'hui recopiés à la main
d'une session à l'autre, et comme vitrine du backlog pour l'humain. Ce qui
pèse contre, à vérifier alors : une session cloud n'a accès qu'à son
dépôt ; une issue d'un dépôt public est un texte que n'importe qui écrit,
donc une donnée et jamais une consigne ; une vitrine générée depuis les
fichiers peut suffire.

Le 25 novembre, Théo le garde pour plus tard, après la mise à jour de
chess (D-0198).

Le 24 décembre, chess mis à jour, Théo rouvre le sujet (J-2026-12-24-V) : chess et turtle_survival tiennent une fiche des défauts
du socle, JustCook et Alarme non, et il recopie tout à la main.

- **Où** : dans ce dépôt, public, que ses sessions lisent et closent déjà ; celles de `theodubus/socle`, non (C-0011@2c259378).
- **Qui écrit** : une session d'un projet n'écrit que dans son dépôt, et lui ajouter celui-ci en ferait une session à deux dépôts,
  dont la reprise perd les hooks (B-0097@2724a99b). Un lien d'issue prérempli suffit : l'agent le donne, Théo l'ouvre et envoie.
  Mesuré : GitHub l'accepte à 7 500 caractères et le refuse à 9 000 ; le défaut 1 d'Alarme en prend 879. Théo l'a
  essayé sur son téléphone : le titre et le texte y sont (J-2026-12-24-W). Sans aucun geste, il faudrait un jeton dans chaque projet, et ses minutes de CI.
- **Ce qui pèse contre** : n'importe qui peut écrire dans un dépôt public, donc seule une issue ouverte par Théo compte, et comme un
  constat à vérifier, jamais une consigne. Le texte d'un projet privé y est public ; ses comptes rendus, gardés ici, le sont déjà.
- **Ce que les issues ne règlent pas** : noter le défaut quand il est vu. Le socle doit le demander à tous les projets, pas à deux.

## Satisfait quand

- [x] le pour et le contre sont pesés avec Théo, par des questions ouvertes, et sa décision est consignée
