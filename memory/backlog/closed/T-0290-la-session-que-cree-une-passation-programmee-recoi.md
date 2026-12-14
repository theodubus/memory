<!-- socle: couche=backlog zone=publique -->
# T-0290 — La session que crée une passation programmée reçoit, de la garde, la consigne de ne pas rendre compte à sa créatrice

> statut : fait · origine : J-2026-12-14-S · besoin : B-0444 · lu : backlog@07bfc71c · ref : ce commit

Un commit, après T-0289. Où va chaque part, et ses octets (D-0289) :

- **Le texte, dans le moteur** : la garde d'une passation programmée en
  attente imprime, après `titre :`, `consigne :` le texte à passer en
  `append_system_prompt`, dans la langue du projet : ne pas rendre
  compte à la session créatrice, son travail se lisant dans la mémoire
  et dans son récap.
- **La règle** : `socle-handoff`, « Programmer », étape 1 : `title` et
  `append_system_prompt`, le `titre` et la `consigne` que la garde
  imprime ; compté avec T-0289, +7 octets sur 92 de marge.
- La note de version, les prompts de mise à jour.

## Fait quand

- [x] La garde d'une passation programmée en attente imprime la consigne, que `socle-handoff` fait passer en `append_system_prompt` ; un test le prouve
