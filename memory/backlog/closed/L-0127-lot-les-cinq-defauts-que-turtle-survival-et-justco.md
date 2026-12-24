<!-- socle: couche=backlog zone=publique -->
# L-0127 — Lot — les cinq défauts que turtle_survival et JustCook ont envoyés par issues

> statut : fait · origine : J-2026-12-24-AC · après : T-0403, T-0404, T-0405, T-0406, T-0407 · lu : backlog@022c8b3d · utilisation-début : 11 % @ 2026-12-25T00:10:00Z, 44 % @ 2026-12-28T02:00:00Z · ref : ce commit · utilisation-fin : 38 % @ 2026-12-25T00:10:00Z, 48 % @ 2026-12-28T02:00:00Z

Les premières issues reçues (217, 218, 219), triées : cinq défauts étroits, trois dans l'installeur, un dans la lecture des tests,
un dans l'empreinte des entrées. T-0405 change un contrôle, T-0406 un format que d'autres parties lisent : revue adversariale.

## Revues

### Passe 1 — 2026-12-24

Commits : ea58bd7d..a898b761

- Bloquant : des guillemets imbriqués dans un gabarit Kotlin retournaient la lecture du reste du fichier
- Bloquant : l'installeur disait la section posée dans un `CLAUDE.md` gardé qu'il laissait tel quel
- Bloquant : la section d'un `CLAUDE.md` gardé passait en double dans l'`AGENTS.md` qui le remplace
- Ouvre : rien
