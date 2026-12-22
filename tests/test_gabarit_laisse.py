"""T-0350 (B-0475, ADR-0163) : une entrée nouvelle de la mémoire laissée
telle que `socle new` l'écrit est refusée. Deux entrées du journal étaient
parties ainsi, le texte refusé par le hook ou écrit dans un autre fichier :
la parole de l'humain qu'elles devaient garder s'y est perdue."""

import contextlib
import io
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from socle import checks_memory as controles_memoire, cli, config, context as contexte, language as langue, \
    memory as memoire
from socle.report import Rapport

# Le type d'entrée et la commande qui le crée.
CREER = {"F": ["fact", "Un fait"], "B": ["need", "Un besoin"], "T": ["task", "Une tâche", "--need", "B-0001"],
         "L": ["batch", "Un lot"], "JA": ["milestone", "Un jalon"], "J": ["journal", "Un événement"],
         "C": ["directive", "Une consigne"], "ADR": ["adr", "Une décision"]}


def git(cwd, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t", "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)}
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


class TestGabaritLaisse(unittest.TestCase):

    def depot(self, lg: str) -> Path:
        """Un dépôt dont la mémoire est en `lg`, un besoin rempli dans sa
        base."""
        racine = Path(self.enterContext(tempfile.TemporaryDirectory(prefix="socle-gabarit-")))
        for chemin, texte in {
                ".socle/policy.toml": f'[memory]\nlanguage = "{lg}"\n',
                "memory/backlog/B-0001-un.md": langue.entete_fichier("backlog", "publique", lg)
                + "\n# B-0001 — Un\n\n> statut : ouvert · origine : fichier:app.py\n\nPour l'essai.\n",
                "app.py": "print('ok')\n"}.items():
            (racine / chemin).parent.mkdir(parents=True, exist_ok=True)
            (racine / chemin).write_text(texte, encoding="utf-8")
        git(racine, "init", "-q", "-b", "main")
        self.commiter(racine)
        return racine

    def commiter(self, racine: Path):
        git(racine, "add", "-A")
        git(racine, "commit", "-qm", "essai")

    def creer(self, racine: Path, type_: str) -> str:
        with contextlib.redirect_stdout(io.StringIO()) as sortie, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cli.main(["--root", str(racine), "new", *CREER[type_]]), 0, type_)
        return next(l for l in sortie.getvalue().splitlines() if "\t" in l).split("\t")[0]

    def refus(self, racine: Path) -> list[str]:
        ctx = contexte.Contexte(config.Projet.charger(racine), etage="git", base="HEAD", tete=None)
        r = Rapport()
        controles_memoire.gabarit(ctx, r)
        return [c.message for c in r.erreurs("memoire.gabarit")]

    def test_chaque_type_laisse_tel_quel_est_refuse_dans_les_deux_langues(self):
        self.assertEqual(set(CREER), set(langue.SQUELETTES["fr"]))
        for lg in ("fr", "en"):
            racine = self.depot(lg)
            self.assertEqual(self.refus(racine), [])
            crees = {self.creer(racine, type_) for type_ in CREER}
            journal = next((racine / "memory/journal").glob("*.md")).read_text(encoding="utf-8")
            self.assertIn(langue.SQUELETTES[lg]["J"], journal)
            refus = self.refus(racine)
            self.assertEqual({m.split("`")[1] for m in refus}, crees, refus)
            self.assertEqual(len(refus), len(CREER))

    def test_une_entree_remplie_a_moitie_est_refusee_et_dit_ce_qui_reste(self):
        racine = self.depot("fr")
        ident = self.creer(racine, "T")
        fichier = next((racine / "memory/backlog").glob(f"{ident}-*.md"))
        texte = fichier.read_text(encoding="utf-8")
        for trou, rempli, reste in (("<le livrable, en principe un commit>", "Le module.", "- [ ] <ce qu'un test vérifie>"),
                                    ("<ce qu'un test vérifie>", "le module répond", "<J-… ou commit:… où la tâche est apparue>")):
            texte = texte.replace(trou, rempli)
            fichier.write_text(texte, encoding="utf-8")
            refus = self.refus(racine)
            self.assertEqual(len(refus), 1, refus)
            self.assertIn(f"« {reste} »", refus[0])
        fichier.write_text(texte.replace("<J-… ou commit:… où la tâche est apparue>", "fichier:app.py"), encoding="utf-8")
        self.assertEqual(self.refus(racine), [])

    def test_une_phrase_qui_cite_le_gabarit_passe(self):
        racine = self.depot("fr")
        self.creer(racine, "J")
        fichier = next((racine / "memory/journal").glob("*.md"))
        trou = langue.SQUELETTES["fr"]["J"]
        fichier.write_text(fichier.read_text(encoding="utf-8").replace(
            trou, f"L'entrée d'hier est partie avec le seul corps\n« {trou} », son texte perdu."), encoding="utf-8")
        self.assertEqual(self.refus(racine), [])

    def test_une_entree_d_avant_la_base_passe_meme_renumerotee(self):
        """L'ajout seul interdit de corriger une entrée vide du journal déjà
        commitée : la refuser bloquerait le dépôt pour toujours."""
        racine = self.depot("fr")
        self.creer(racine, "J")
        ident = self.creer(racine, "B")
        self.commiter(racine)
        self.assertEqual(self.refus(racine), [])
        fichier = next((racine / "memory/backlog").glob(f"{ident}-*.md"))
        texte = fichier.read_text(encoding="utf-8")
        fichier.unlink()
        (racine / "memory/backlog/B-0009-un-besoin.md").write_text(
            texte.replace(f"# {ident}", "# B-0009").replace("> statut : ouvert", f"> statut : ouvert · ancien : {ident}"),
            encoding="utf-8")
        self.assertEqual(memoire.Memoire.charger(racine).entree("B-0009").anciens, [ident])
        self.assertEqual(self.refus(racine), [])


if __name__ == "__main__":
    unittest.main()
