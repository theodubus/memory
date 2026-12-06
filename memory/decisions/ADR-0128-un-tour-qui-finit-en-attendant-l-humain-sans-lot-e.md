<!-- socle: couche=decisions zone=publique -->
# ADR-0128 — Un tour qui finit en attendant l'humain, sans lot en cours, retire ses réveils de reprise ; ceux d'une session archivée du même dépôt se désactivent sans demander

> statut : acceptée · date : 2026-12-05 · source : B-0416@26994f35, T-0255@c2da5913, D-0235@2eec26f8, ADR-0050@da14d54e, ADR-0107@b9f3e852, ADR-0110@5263f8fb, J-2026-12-05-A@bf391dd8 · lu : decisions@f594002f

## Contexte

Depuis D-0235@2eec26f8 (point 6), les deux réveils de reprise restent d'un
tour à l'autre, et ne se retirent qu'au rangement d'une session qui passe
la main ou sur l'ordre de l'humain : les armer et les retirer à chaque tour
coûtait environ un appel sur dix. Le retour 2 de turtle_survival et le 13
de chess (B-0416@26994f35, J-2026-12-05-A) le montrent en usage : une
session qui finit en attendant l'humain garde les siens, qui tirent des
jours plus tard dans une session archivée ; la session suivante les voit,
mais le skill lui interdit d'y toucher sans l'humain, et chez chess trois
sessions de suite l'ont redit à l'humain.

## Décision

1. Les réveils restent tant qu'il reste du travail à reprendre : un lot en
   cours dans l'état, un sous-agent ou une commande en arrière-plan, une
   CI attendue ; l'attente à heure bornée garde sa règle (ADR-0107@b9f3e852).
2. Un tour qui finit en attendant l'humain, sans lot en cours ni attente
   bornée, retire les siens (`delete_trigger`) : rien n'y est à reprendre ;
   le tour suivant qui agit les réarme, comme au premier tour. Le skill
   `socle-batch` le redit au tour qui attend la fusion par l'humain, le lot
   clos.
3. Les réveils de ces deux noms, pour ce dépôt, dont la session est
   archivée, une session les désactive sans demander (`update_trigger`,
   `enabled: false`), et son récap le dit, avec leurs heures : leur session
   ne reprendra rien. Une passation programmée qui attend se dit toujours à
   l'humain, et ne s'annule qu'à sa demande : elle porte du travail.

## Conséquences

Une séance qui alterne attente de l'humain et lots paie deux appels de
plus par lot (retirer, réarmer), au lieu d'un appel sur dix à chaque
tour ; aucun réveil ne survit à la session qu'il servait, hors d'une
coupure, et l'humain n'a plus à les désactiver. Le gabarit de
`socle-resume`, ses tests de texte (ADR-0110) et le guide le disent. Pour
défaire : rendre au skill la phrase « la fin d'un tour n'en retire
aucun ».
