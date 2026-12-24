<!-- socle: couche=demandes zone=publique -->
# D-0380 — Laisser le hook comme aujourd'hui pour un script refusé parce que son texte cite la commande du socle

> date : 2026-12-24 · forme : séance

## Question posée

Faut-il rouvrir le hook pour un refus à tort qui revient ? Quand l'agent écrit un fichier libre par un script, et que le texte de ce script cite la commande du socle, le hook refuse. L'agent refait alors l'écriture avec l'outil d'édition : un appel perdu à chaque fois, rien de bloqué. turtle_survival l'a vu deux fois (issue 217).

- Laisser comme aujourd'hui : c'est ce que je recommande. Tu avais décidé que le hook ne change que pour un refus qui bloque un vrai travail (ADR-0098@3081a5ed).
- Corriger ce seul cas : le hook ignorerait la commande du socle citée dans un texte, mais il n'arrêterait plus un script qui la lance lui-même.
