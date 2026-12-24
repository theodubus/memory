# La mise à jour d'Alarme du 24 décembre 2026, et son tri

Théo a collé ce compte rendu dans la conversation de l'atelier
(J-2026-12-24-S). Le texte est celui d'Alarme, tel quel, dans un bloc : ses
chemins et ses identifiants sont ceux d'Alarme.

````text
Alarme, mise à jour du socle. Ligne reconstituée, l'installeur ayant tourné dans la session d'avant :
mise à jour : moteur 0.3.0 (dernière note 2026-12-22-j) → 0.3.3 (dernière note 2026-12-23-p)
Notes : 19 reçues, aucune ne demandait de geste.
Fichiers protégés changés : .claude/settings.json, les skills socle-handoff et socle-update, socle-private-memory
supprimé, .github/workflows/socle.yml, .socle/engine.lock, le moteur. Validés par D-0036.
Refus du hook pendant la mise à jour : inconnus d'ici, leur trace est restée dans l'autre conteneur.

Défaut 1. tests_reader.sans_commentaires (0.3.3), adaptateur Python : une apostrophe dans un commentaire « # »
ouvre une chaîne fantôme. Si la docstring suivante en contient une aussi, le code entre deux docstrings
disparaît, et tests.code-teste dit qu'aucun test ne nomme une fonction pourtant testée. À reproduire :
  # le nombre d'erreurs
  class A:
      """L'aide."""
      def test_a(self): self.assertEqual(lire(1), 2)
      def test_b(self):
          """Un mot."""
« lire » est perdu ; sans l'apostrophe du commentaire, il est vu.

Défaut 2. socle-copy.yml tourne sur ubuntu-latest, passé à la 26.04 : un projet dont les outils dépendent
de la version d'Ubuntu ne peut pas la choisir. Contourné ici en fixant nos versions.
````

## Le tri

Revu de façon critique (C-0029@4ec7bc8f), par
`docs/fabrication/but-et-tri.md`, contre le code de l'atelier
(J-2026-12-24-S). Les deux défauts sont fondés et entrent dans JA-0006.

- **L'apostrophe d'un commentaire** (B-0530) : rejoué sur la version livrée,
  à l'identique. Le défaut n'est pas propre à Python : en Rust, une ouverture
  de bloc citée dans un commentaire (`// voir /*`) cachait de même le code
  jusqu'au bloc suivant, et un guillemet seul le fait en JavaScript.
- **La version d'Ubuntu** (B-0531) : le journal d'une CI de l'atelier du
  24 décembre donne bien Ubuntu 26.04.1 sous `ubuntu-latest`. Le cas dépasse
  la copie publique : la CI et le balayage de mutation ont la même ligne, dans
  des fichiers protégés que l'installeur récrit, et aucune voie permise ne la
  changeait. Le contournement d'Alarme tient ; il n'a rien à défaire.
