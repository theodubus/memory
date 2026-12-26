<!-- socle: couche=backlog zone=publique -->
# B-0545 — La fusion d'une pull request est refusée dès que l'agent a un commit d'avance sur elle, le travail suivant

> statut : fait · origine : J-2026-12-26-A · ref : ADR-0126@5547db05, ADR-0098@3081a5ed, J-2026-12-26-H · lu : backlog@c6045062

Mesuré chez chess en 0.5.0 (issue 226, chess-B-0161) : huit refus en vingt et un lots, tous à tort. L'agent attend la CI en continuant
le travail, comme le skill `socle-batch` le demande ; quand elle est verte, sa tête locale a un commit de plus, et le hook refuse la
fusion : il exige que `sha` soit la tête locale. Le code le confirme (`fusion_par_l_api`, `engine/socle/hooks.py`).

La correction : `sha` est la tête d'une branche que ce clone a poussée, la tête locale ou non. Ce qu'ADR-0126 arrête reste arrêté :
GitHub ne fusionne que la pull request dont la tête est ce commit, et ce commit, ce clone l'a poussé.

L'agent s'en sort à l'appel suivant : rien n'est bloqué, et la règle de Théo ne rouvre le hook que sur un refus qui bloque (ADR-0098).
La question lui est donc posée (D-0386).

## Satisfait quand

- [x] L'agent fusionne sa pull request, CI verte, avec un commit d'avance pas encore poussé
- [x] Un commit que ce clone n'a pas poussé, ou un autre dépôt, reste refusé
