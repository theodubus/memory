<!-- socle: couche=demandes zone=publique -->
# D-0370 — Pour Alarme, l'agent lit le résultat des tests dans la copie publique, sans jeton, et ce résultat ne paraît pas sur la pull request privée

> date : 2026-12-23 · forme : séance

## Question posée

**3. Les tests d'Alarme, réexpliqués.** Alarme restera dans son dépôt privé, et ses tests tourneront dans une copie publique de son code, où la CI est gratuite. Leur résultat naît donc dans la copie, pas dans ton dépôt privé. La question est de savoir où tu veux le voir :
- **Sans jeton (conseillé) :** je lis le résultat dans la copie et je te le dis. Sur la page de ta pull request privée, tu ne verras que les contrôles du socle, pas les tests. Tu n'as rien de plus à installer.
- **Avec un jeton :** les tests s'affichent aussi sur cette page, en vert ou en rouge. Pour cela, la copie doit pouvoir écrire dans ton dépôt privé : tu crées un jeton GitHub, tu le ranges dans les secrets du dépôt public, et tu le refais s'il expire.

Si tu ne regardes pas les pull requests d'Alarme toi-même, le jeton ne t'apporte rien. On pourra l'ajouter plus tard.

Pour Alarme, sans jeton ou avec ?
