<!-- socle: couche=backlog zone=publique -->
# L-0117 — Lot — la fusion automatique à l'essai, et le code de la 0.3.3 rentré sans version publiée

> statut : fait · origine : J-2026-12-23-AE · après : T-0377 · lu : backlog@eb9d41fd · utilisation-début : 40 % @ 2026-12-23T18:30:00Z, 76 % @ 2026-12-28T14:00:00Z · ref : ce commit · utilisation-fin : 65 % @ 2026-12-23T18:30:00Z, 80 % @ 2026-12-28T14:00:00Z

T-0377 change le hook et ses tests ; sa preuve est la fusion elle-même. La pull request 206, qui
porte la 205, est cette fusion : son numéro revient à 0.3.2 et les notes de la 0.3.3 passent sous
« À venir », pour qu'elle ne publie rien (D-0366, D-0353@d5e6e896).

## Revues

### Passe 1 — 2026-12-23

Commits : 5aa09def..15ab0593
- Bloquant : une fonction nouvelle prend le nom d'une autre du même module, et la remplace ; l'auto-test l'attrape
- Bloquant : le skill fait armer sans attendre Python 3.11, contre ADR-0124, sans qu'aucune décision ne l'amende
- Ouvre : rien
