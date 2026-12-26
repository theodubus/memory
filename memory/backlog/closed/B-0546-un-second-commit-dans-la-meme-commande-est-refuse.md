<!-- socle: couche=backlog zone=publique -->
# B-0546 — Un second commit dans la même commande est refusé à chaque fois, et aucune instruction ne le dit d'avance

> statut : fait · origine : J-2026-12-26-A · ref : B-0078, ADR-0121, ce commit · lu : backlog@c6045062

Mesuré chez chess en 0.5.0 (issue 226, chess-B-0161) : treize refus de `hooks.filtre` en vingt et un lots, deux commits dans une même
commande, ou un script qui commite puis révoque. Le refus est voulu (B-0078) : le filtre de l'agent ne passe qu'une fois par commande,
et compter ses passages par commit est ce qui voit des hooks qui ont cessé de tirer. Mais rien ne dit la règle avant de la heurter :
ni la section du socle, ni un skill.

La dire coûte une ligne ; l'assouplir, comme chess le propose, rendrait muet dix minutes le contrôle des hooks déchargés.

## Satisfait quand

- [x] Les instructions que lit chaque session disent qu'un commit se lance dans sa propre commande
