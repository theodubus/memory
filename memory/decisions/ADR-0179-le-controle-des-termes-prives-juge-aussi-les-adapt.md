<!-- socle: couche=decisions zone=publique -->
# ADR-0179 — Le contrôle des termes privés juge aussi les adaptateurs, qui partent avec le code (amende ADR-0178)

> statut : acceptée · date : 2026-12-23 · source : ADR-0178@ecd404bf, D-0366@cbb13577 · lu : decisions@05f41a1e

## Contexte

ADR-0178@ecd404bf (point 3) range tout `.socle/` parmi ce qui ne devient jamais public, où un
terme privé s'écrit librement. La copie publique du code emporte pourtant l'adaptateur
(`docs/fabrication/copie-publique-specification.md`, « La copie », point 3) : sans lui, les tests ne se
lancent pas dans la copie. Un adaptateur nomme des dossiers et des paquets, où peut figurer
le nom d'un client. La revue du lot l'a vu.

## Décision

Les adaptateurs, `.socle/adapter.toml` et ceux des autres langages, se jugent comme le code : un
terme privé dans leur contenu ou leur nom est refusé. Le reste de `.socle/` ne part jamais, le moteur
excepté, qui ne porte rien du projet.

Le modèle de menace d'ADR-0178@ecd404bf gagne une limite : un terme ajouté puis retiré sur la
même branche ne demande pas l'humain, le contrôle comparant la liste à la base.

Écarté : attendre le contrôle que la copie fera sur l'arbre exact qui part. Il viendra aussi,
mais il arrêterait la copie après coup, là où celui-ci prévient à l'écriture.

## Conséquences

Un projet privé qui a une liste de termes et un adaptateur qui en cite un doit renommer ou
retirer le terme. Aucun projet n'a de liste aujourd'hui. Se défait en retirant une ligne de
`engine/socle/private.py`.
