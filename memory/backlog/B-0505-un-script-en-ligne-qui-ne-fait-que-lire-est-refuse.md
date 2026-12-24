<!-- socle: couche=backlog zone=publique -->
# B-0505 — Un script en ligne qui ne fait que lire est refusé dès qu'il cite un chemin protégé

> statut : ouvert · origine : J-2026-12-22-AJ · lu : backlog@b716951d · réserve : un appel perdu à chaque fois, le refus dit sa voie ; à rouvrir s'il arrête un travail · trié : L-0125

Vu le 22 décembre chez turtle_survival
(`docs/fabrication/turtle_survival/mise-a-jour-2026-12-22-faite.md`, gêne 5),
puis chez chess, qui lisait ainsi les notes de version à sa mise à jour : un
script passé à python par un heredoc, qui lisait un fichier du moteur, est
refusé comme une écriture. Le hook ne sait pas ce qu'un tel script fait.
Le refus du 8 décembre (J-2026-12-08-E), une écriture qui citait la commande du
socle, était un autre cas. Le prix est le même : un appel refait autrement.

## Satisfait quand

- [ ] Un script en ligne qui lit un fichier protégé sans l'écrire passe
