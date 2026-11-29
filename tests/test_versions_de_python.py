"""ADR-0123 (B-0396) : la CI du socle tourne aussi sous Python 3.11 et
3.14, dans un workflow de l'atelier, `python-versions.yml`, en parallèle de
`socle.yml`. Ses déclencheurs restent ceux de `socle.yml`, sa matrice garde
le plancher que le lanceur exige, et chaque version lance la même
commande."""

import re
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
VERSIONS = RACINE / ".github/workflows/python-versions.yml"
CI_DU_SOCLE = RACINE / ".github/workflows/socle.yml"
LANCEUR = RACINE / "engine/socle/templates/launcher.py"
SKILL_DE_L_ATELIER = RACINE / ".claude/skills/delegate-lot/SKILL.md"


def bloc(texte: str, cle: str) -> list[str]:
    """Les lignes du bloc de premier niveau `cle:`, sans les commentaires ni
    les lignes vides, jusqu'à la clé de premier niveau suivante."""
    lignes, dedans = [], False
    for ligne in texte.splitlines():
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            continue
        if not ligne.startswith((" ", "\t")):
            dedans = ligne.split("#", 1)[0].rstrip() == f"{cle}:"
            continue
        if dedans:
            lignes.append(ligne.rstrip())
    return lignes


def matrice(texte: str) -> list[str]:
    """Les versions de Python de la matrice du workflow."""
    m = re.search(r"^\s+python:\s*\[(?P<liste>[^\]]*)\]", texte, re.M)
    return [v.strip().strip("'\"") for v in m.group("liste").split(",")] if m else []


class VersionsDePython(unittest.TestCase):
    def setUp(self):
        self.versions = VERSIONS.read_text(encoding="utf-8")

    def test_le_bloc_lit_les_lignes_de_sa_cle_et_s_arrete_a_la_suivante(self):
        texte = "name: x\n\non:\n  # commentaire\n  push:\n    tags: [\"**\"]\n\npermissions:\n  contents: read\n"
        self.assertEqual(bloc(texte, "on"), ["  push:", '    tags: ["**"]'])
        self.assertEqual(bloc(texte, "permissions"), ["  contents: read"])
        self.assertEqual(bloc(texte, "jobs"), [])

    def test_les_declencheurs_sont_ceux_de_la_ci_du_socle(self):
        attendus = bloc(CI_DU_SOCLE.read_text(encoding="utf-8"), "on")
        self.assertTrue(attendus, "socle.yml sans déclencheurs lisibles")
        self.assertEqual(bloc(self.versions, "on"), attendus)

    def test_la_matrice_garde_le_plancher_du_lanceur_et_le_python_de_theo(self):
        m = re.search(r"sys\.version_info\s*<\s*\((\d+),\s*(\d+)\)", LANCEUR.read_text(encoding="utf-8"))
        self.assertIsNotNone(m, "le plancher du lanceur ne se lit plus")
        plancher = f"{m.group(1)}.{m.group(2)}"
        versions = matrice(self.versions)
        self.assertIn(plancher, versions)
        self.assertIn("3.14", versions)
        self.assertNotIn("3.12", versions, "3.12 est déjà la version de socle.yml")

    def test_la_fusion_laisse_de_cote_le_travail_sous_3_14_que_le_workflow_nomme(self):
        # ADR-0124 (C-0033) : l'attente de la fusion laisse de côté le travail
        # sous 3.14 par son nom ; un travail renommé n'y reviendrait pas sans
        # bruit.
        m = re.search(r"^\s+name:\s*(?P<nom>.*\$\{\{ matrix\.python \}\}.*)$", self.versions, re.M)
        self.assertIsNotNone(m, "le nom du travail ne dit plus sa version")
        travail = m.group("nom").strip().replace("${{ matrix.python }}", "3.14")
        skill = " ".join(SKILL_DE_L_ATELIER.read_text(encoding="utf-8").split())
        self.assertIn(f"l'attente laisse de côté le travail « {travail} » de `python-versions.yml`", skill)
        self.assertIn("Un échec déjà connu sous 3.14 arrête la fusion.", skill)

    def test_chaque_version_lance_la_commande_de_la_ci_du_socle(self):
        self.assertIn("python-version: ${{ matrix.python }}", self.versions)
        commande = 'python3 .socle/socle ci --base "$BASE"'
        self.assertIn(commande, CI_DU_SOCLE.read_text(encoding="utf-8"))
        self.assertIn(commande, self.versions)
        self.assertIn("fail-fast: false", self.versions)


if __name__ == "__main__":
    unittest.main()
