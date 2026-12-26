<!-- socle: couche=backlog zone=publique -->
# B-0543 — Une parole de l'humain qui ne vaut que pour la session devient une consigne permanente

> statut : fait · origine : J-2026-12-26-A · ref : B-0377, ce commit · lu : backlog@c6045062

Vu chez turtle_survival en 0.5.0 (issues 225 et 227, turtle_survival-B-0047) : Théo écrit « Ignore le quota hebdo pour cette session ».
Les instructions rangent en consigne toute parole « qui vaut au-delà du tour » ; l'agent en a fait une consigne en vigueur, que chaque
démarrage injecte, puis l'a levée en fin de session. Théo a demandé pourquoi une consigne permanente pour une seule session. Oubliée,
elle s'appliquerait à toutes les suivantes. B-0377 avait déjà sorti des consignes les décisions et les attentes, pas ce cas.

## Spécification

Une parole bornée à la session s'écrit, mot pour mot et datée, au chantier actif, que le démarrage et chaque compactage redonnent, et
au journal, qui la garde. La session la retire quand elle finit ; une session neuve qui en trouve une d'une autre la retire de même.
Écarté : une consigne avec une date de fin, un champ et un contrôle de plus pour une ligne ; une décision de séance, que rien ne
redonne après un compactage.

## Satisfait quand

- [x] Les instructions et le skill des demandes disent où va une parole bornée à la session, et quand elle s'en va
