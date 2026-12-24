<!-- socle: couche=backlog zone=publique -->
# T-0404 — Le corps d'une fonction se lit sans les accolades des chaînes de plusieurs lignes

> statut : fait · origine : J-2026-12-24-AC · besoin : B-0534 · lu : backlog@022c8b3d · ref : ce commit

L'extraction d'une fonction (`extraire`) masque dans le texte entier les chaînes entre guillemets triples et les chaînes brutes
de Rust, en sautant les commentaires et les autres chaînes ; le compte des accolades se fait sur ce texte masqué, aux mêmes
colonnes, et le corps rendu reste celui du fichier.

## Fait quand

- [x] L'exemple de JustCook, écrit en bloc puis en `= runTest { … }`, passe `tests.creux` ; en bloc, il était refusé avant
- [x] En Java, en C# et en Rust, la même forme se lit entière
- [x] Un test creux avec une telle chaîne, suivi d'un test qui affirme, reste refusé
