<!-- socle: couche=passation zone=publique -->
# Passation

> écrite : 2026-12-23T12:06:45Z · branche : claude/practical-faraday-brd7v1 · chaîne : 0
> départ : 2026-12-23T12:08:00Z · utilisation : 0 % @ 2026-12-23T17:00:00Z, 0 % @ 2026-12-28T02:00:00Z · coût : 34 % (L-0114), 6 % (L-0112) · plafond-semaine : 85 %

Ce qui attend : L-0116 : corriger les quatre bloquants de la passe 2 (cas et remèdes dans J-2026-12-23-T), un test chacun qui échoue avant, sur 6abb6de8 et b392ced1. Trois tiennent en quelques lignes : les relire soi-même, sans troisième passe si la conception ne change pas. Puis clore L-0116 et B-0515, ouvrir la pull request (aucune n'est ouverte), la fusionner, et vérifier que la 0.3.3, déjà numérotée, est publiée. Un test qui lance l'installeur vise toujours le projet d'essai, jamais le dossier courant (J-2026-12-23-S).
