<!-- socle: couche=backlog zone=publique -->
# L-0086 — Lot — les faux refus et l'heure de départ : les rangs d'un bloc de code, les chevrons des demandes, l'heure demandée, le rang égal

> statut : fait · origine : J-2026-12-16-E · après : T-0307, T-0308, T-0309, T-0310, T-0313 · lu : backlog@61369264 · utilisation-début : 3 % @ 2026-12-17T03:20:00Z, 81 % @ 2026-12-21T02:00:00Z · ref : ce commit · utilisation-fin : 49 % @ 2026-12-17T03:20:00Z, 87 % @ 2026-12-21T02:00:00Z

Quatre tâches de JA-0006, deux faux refus et deux sorties de la
passation et de l'état : les rangs numérotés d'un bloc de code pris pour
la feuille de route (T-0307), les chevrons et l'exemple `L-NNNN` du
contrat des demandes (T-0308), l'heure de départ que l'humain demande à
une passation programmée (T-0309), deux jalons au même rang (T-0310).

T-0313 (B-0463, D-0303) s'y ajoute, une sortie de l'état comme
T-0310. T-0314, venu de L-0085, en sort pour L-0087 (J-2026-12-16-W) :
ses valeurs attendues demandent une validation qui nomme chaque test.

## Revues

### Passe 1 — 2026-12-16

Commits : c5ef9db1..94db5fdb
- Bloquant : `--start` sautait le refus d'un lot qui ne tient dans aucune fenêtre entière (ADR-0120) ; `verifier_le_cout` s'applique aussi à l'heure demandée
- Ouvre : rien
