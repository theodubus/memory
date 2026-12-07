<!-- socle: couche=decisions zone=publique -->
# ADR-0131 — La reprise suit les étapes de la garde sans charger socle-handoff, réservé au refus et à l'écriture d'une passation ; une session réveillée par sa passation arme ses réveils sur les heures de la garde

> statut : acceptée · date : 2026-12-07 · source : B-0402@1bd16486, T-0267@af2a5de6, D-0265@c1e77bec, D-0273@db563632, ADR-0129@c3827e0e, ADR-0130@56d5a577 · lu : decisions@a5d89c0c

## Contexte

Chess a mesuré un coût fixe à chaque reprise (B-0402) : l'agent chargeait
le skill `socle-handoff` entier pour apprendre ce que la garde imprimait
presque déjà, puis relisait les événements de la session et listait les
réveils, alors qu'une session réveillée par sa passation programmée n'en
a aucun. T-0267 fait imprimer à la garde acceptée chaque étape de la
reprise, numérotée, dont les heures des réveils sur les remises à zéro
encore à venir que porte une passation programmée. Théo a validé la
phrase nouvelle du gabarit d'`AGENTS.md` (D-0265), et écarté la mesure
préalable des réveils : corriger coûte autant que mesurer (D-0273).

## Décision

1. **La reprise.** La section du socle des gabarits `AGENTS.md` et
   `AGENTS.en.md` : un premier message qui demande de reprendre lance
   `git fetch --prune origin`, puis `python3 .socle/socle handoff check`,
   dont il suit les étapes ; le skill `socle-handoff` se charge sur un
   refus de la garde, ou pour écrire une passation. Sa description le
   dit, et sa section « La session neuve » aussi ; le paragraphe de la
   tête locale en retard en sort, la garde l'imprimant en première étape.
2. **Les réveils.** Le gabarit de `socle-resume` : une session réveillée
   par sa passation programmée prend les heures des réveils que sa garde
   a imprimées, sans relire `list_events`, une fenêtre que la garde ne
   nomme pas se lisant comme avant ; elle n'a aucun réveil à son premier
   tour, et ne les liste pas.
3. **La marge de la section.** La phrase nouvelle passe la section
   française sous la marge de 600 octets que garde son test. Deux
   phrases de « Livrer le travail », que les skills disent déjà, en
   sortent, en français et en anglais : ce que nomme l'annonce d'un lot
   (« les tâches, leur taille, le jalon qu'elles servent », le skill
   `socle-batch`), et le classement d'un constat au backlog et le récap
   des écartés (le skill `socle-review`, « Pour le backlog », « Écarté »).

## Conséquences

Une reprise acceptée ne charge plus `socle-handoff` (8 à 9 Ko), ni ne
relit les événements ni ne liste les réveils d'une session réveillée par
sa passation. Une étape mal imprimée égarerait la session neuve : les
tests de la garde jugent chaque cas (`tests/test_passation.py`,
`TestLesEtapes`). Défaire : rendre au gabarit d'`AGENTS.md` sa phrase
d'avant, qui charge le skill, et aux deux skills leurs paragraphes.
