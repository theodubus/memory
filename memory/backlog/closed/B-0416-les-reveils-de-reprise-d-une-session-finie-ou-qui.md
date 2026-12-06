<!-- socle: couche=backlog zone=publique -->
# B-0416 — Les réveils de reprise d'une session finie, ou qui a passé la main, lui survivent et tirent pour rien ; une autre session ne peut que les signaler

> statut : fait · origine : J-2026-12-05-A · lu : backlog@c68c35ac · ref : ADR-0130

Le retour 2 de turtle_survival et le 13 de chess (J-2026-12-05-A), vus
en usage. Le skill `socle-resume` ne retire les deux réveils de reprise
qu'au rangement d'une session qui passe la main, ou sur l'ordre de
l'humain ; une session qui finit en attendant l'humain garde les siens,
qui tirent des jours plus tard dans une session archivée, et une session
qui passe la main sans les retirer (chez chess, le 4 décembre) les
laisse aussi, rien ne le vérifiant. La session suivante les voit, mais
le même skill lui interdit d'y toucher sans l'humain : chez chess, trois
sessions de suite l'ont redit à l'humain.

## Satisfait quand

- [x] Un tour qui finit en attendant l'humain, sans lot en cours, ne laisse aucun réveil de reprise armé
- [x] Une session désactive d'elle-même les réveils de reprise d'une session archivée du même dépôt, et le dit dans son récap
