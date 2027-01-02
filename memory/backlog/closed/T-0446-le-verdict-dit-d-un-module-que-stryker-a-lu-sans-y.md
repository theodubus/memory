<!-- socle: couche=backlog zone=publique -->
# T-0446 — Le verdict dit d'un module que Stryker a lu sans y créer de mutant qu'il n'a rien à muter, sans casser

> statut : fait · origine : J-2027-01-02-A · besoin : B-0569 · lu : backlog@bde3a3b9 · ref : ce commit

Le lecteur de Stryker rend, parmi les modules que son rapport omet, ceux que `config.mutate` désigne ; le verdict les tient pour lus, sans mutant. La référence et la page des adaptateurs le disent.

## Fait quand

- [x] sur un vrai rapport de Stryker, le module de l'issue donne un avertissement qui dit qu'il n'a rien à muter, et le verdict passe ; « à mesurer », il reçoit son plafond nul
- [x] sur le même rapport, un module que les motifs excluent, ne désignent qu'en partie, ou qu'`ignorePatterns` écarte casse toujours
- [x] les motifs se lisent comme minimatch les lit, ceux par défaut de Stryker compris
