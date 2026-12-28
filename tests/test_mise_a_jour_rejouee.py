"""B-0368 (D-0219) : la mise à jour de chess, rejouée avant de lui donner son
prompt. L'étape de la demande seule a cassé aux deux mises à jour réelles,
chaque fois autrement (B-0196, B-0357), et les tests de T-0201 simulent
l'ancien moteur par une copie de celui de la tête.

Ici, le moteur que chess a reçu, pris dans l'historique de ce dépôt par
`git archive`, installe un projet et sa mémoire, que ses propres hooks git
commitent et poussent vers un dépôt nu ; le moteur de la tête le met à jour,
comme en session cloud ; puis, dans l'ordre que disent les étapes « Et
maintenant » de l'installeur, la demande seule se commite et se pousse par
les vrais hooks git, et après la réponse de l'humain, les fichiers de la
mise à jour.

T-0353 (ADR-0164) : la même mise à jour part aussi de la première version
numérotée, et de la dernière publiée : « mets à jour le socle » suffit d'où
que parte un projet qui en a une."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from socle import verification, versions
from socle.selftest import DEMANDE_BONNE

RACINE = Path(__file__).resolve().parent.parent

# Le commit de ce dépôt dont le moteur est celui qu'a chess : le dernier
# qui change `engine/` avant la fusion de la PR #210, la 0.3.3, que chess a
# reçue le 24 décembre (notes jusqu'à 2026-12-23-p). La mise à jour suivante
# de chess l'avance au commit dont elle aura reçu le moteur, dans le premier
# lot qui change ensuite `engine/` (B-0368).
MOTEUR_DE_CHESS = "4230496bf285fbc846b3f1a6d0ecf9c87cede1f8"

# La première version dont la mise à jour est garantie (C-0047).
PREMIERE_VERSION = (0, 3, 0)
FICHIER_DU_NUMERO = "engine/socle/__init__.py"


def versions_publiees(depot: Path) -> dict[versions.Numero, str]:
    """Chaque version numérotée depuis la première garantie, et le commit
    qui l'a publiée : celui de la branche par défaut (`origin/main`) où le
    numéro a changé, que la distribution a poussé tel quel. L'historique le
    dit : aucune table à tenir."""
    def git(*args: str) -> str:
        return subprocess.run(["git", *args], cwd=depot, env=environnement(), capture_output=True, text=True).stdout

    res: dict[versions.Numero, str] = {}
    for sha in git("log", "--first-parent", "--reverse", "--format=%H", "origin/main", "--", FICHIER_DU_NUMERO).split():
        m = re.search(r'(?m)^VERSION = "([^"]+)"$', git("show", f"{sha}:{FICHIER_DU_NUMERO}"))
        n = versions.numero(m[1] if m else None)
        if n and n >= PREMIERE_VERSION:
            res.setdefault(n, sha)
    return res


def a_rejouer(publiees: dict[versions.Numero, str]) -> list[str]:
    """Les commits d'où rejouer la mise à jour : la première version et la
    dernière. Celles d'entre les deux, que ces deux bornes encadrent, ne
    coûtent rien à la CI."""
    return list(dict.fromkeys([publiees[min(publiees)], publiees[max(publiees)]])) if publiees else []


ETAPES_RAPIDES = bool(os.environ.get(verification.RAPIDE))

TEST = ("import unittest\n\nfrom calc import double\n\n\nclass T(unittest.TestCase):\n"
        "    def test_double(self):\n        self.assertEqual(double(2), 4)\n")


def environnement(**plus: str) -> dict:
    """Ni session d'agent, ni réglage hérité du socle, de git ou de Python :
    le projet se juge comme dans un terminal neuf."""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "GIT_", "GITHUB_", "SOCLE_", "PYTHON"))}
    env.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t",
               GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", PYTHONDONTWRITEBYTECODE="1", **plus)
    return env


@unittest.skipIf(ETAPES_RAPIDES, "trop long pour une étape rapide : la CI le joue à chaque push")
class TestMiseAJourDeChessRejouee(unittest.TestCase):
    """Chaque commit et chaque push passe par les hooks git que l'installeur
    a branchés (`core.hooksPath`) : un refus fait échouer le test, avec la
    sortie du hook."""

    ANCIEN = MOTEUR_DE_CHESS  # le commit dont le moteur installe le projet
    NEUF = RACINE / "engine"  # le moteur qui le met à jour

    def setUp(self):
        present = subprocess.run(["git", "cat-file", "-e", self.ANCIEN + "^{commit}"], cwd=RACINE,
                                 env=environnement(), capture_output=True)
        if present.returncode:
            self.skipTest(f"l'historique de ce dépôt n'a pas {self.ANCIEN[:10]}, le moteur qu'a chess (un clone "
                          "superficiel ?) : `git fetch --unshallow` le donne")
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-chess-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        self.ancien, self.racine = self.dossier / "ancien", self.dossier / "projet"
        self.ancien.mkdir()
        self.racine.mkdir()
        archive = subprocess.run(["git", "archive", self.ANCIEN, "engine/socle"], cwd=RACINE,
                                 env=environnement(), capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(self.ancien)], input=archive, check=True)

    def lancer(self, *commande: str, attendu: int | None = 0, **env: str) -> str:
        p = subprocess.run(list(commande), cwd=self.racine, env=environnement(**env), capture_output=True,
                           text=True)
        if attendu is not None:
            self.assertEqual(p.returncode, attendu, f"`{' '.join(commande)}` :\n{p.stdout}{p.stderr}")
        return p.stdout + p.stderr

    def socle(self, *args: str, **env: str) -> str:
        return self.lancer("python3", ".socle/socle", *args, **env)

    def installer(self, moteur: Path, *options: str, **env: str) -> str:
        # Comme chez chess : `PYTHONPATH=<moteur> python3 -m socle install`.
        # Son code de sortie n'est pas jugé : les commits et les pushs qui
        # suivent jugent ce qu'il a posé.
        return self.lancer("python3", "-m", "socle", "install", "--target", ".", *options, attendu=None,
                           PYTHONPATH=str(moteur), **env)

    def poser_la_memoire(self, journal: str):
        """Un besoin et sa tâche, écrits par l'ancien moteur (`socle new`),
        leurs gabarits remplis."""
        self.socle("new", "need", "Le module de calcul triple aussi")
        self.socle("new", "task", "Ajouter la fonction triple", "--need", "B-0001")
        for f, corps in (("B-0001", "Le module double ses entrées ; il doit aussi les tripler."),
                         ("T-0001", "La fonction `triple` dans `calc.py`.\n\n## Fait quand\n\n"
                                    "- [ ] `triple` est dans `calc.py`, nommée par un test")):
            chemin = next((self.racine / "memory/backlog").glob(f"{f}-*.md"))
            texte = re.sub(r"origine : <[^>]*>", f"origine : {journal}", chemin.read_text())
            texte = re.sub(r"(?m)^<(?!!--)[^>]*>$", corps, texte)
            chemin.write_text(texte.replace("<un résultat, jamais une implémentation>", "`triple(2)` rend 6"))

    def test_la_demande_seule_puis_les_fichiers_passent_les_hooks_git(self):
        # Le projet, installé par le moteur de chess ; sa mémoire, commitée
        # et poussée par les hooks git de ce moteur.
        self.lancer("git", "init", "-q", "-b", "main")
        (self.racine / "calc.py").write_text("def double(x):\n    return 2 * x\n")
        (self.racine / "tests").mkdir()
        (self.racine / "tests/__init__.py").write_text("")
        (self.racine / "tests/test_calc.py").write_text(TEST)
        sortie = self.installer(self.ancien / "engine", "--adapter", "python", "--owner", "@essai", "--human", "Théo")
        self.poser_la_memoire(re.search(r"journal ouvert par (J-[\w-]+)", sortie)[1])
        self.lancer("git", "add", "-A")
        self.lancer("git", "commit", "-qm", "Installer le socle")
        self.lancer("git", "init", "-q", "--bare", str(self.dossier / "origine.git"))
        self.lancer("git", "remote", "add", "origin", str(self.dossier / "origine.git"))
        self.lancer("git", "push", "-q", "-u", "origin", "main")
        self.lancer("git", "remote", "set-head", "origin", "main")

        # La mise à jour par le moteur neuf, en session cloud, sur une
        # branche neuve : la demande seule d'abord, commitée et poussée.
        self.lancer("git", "checkout", "-q", "-b", "maj")
        sortie = self.installer(self.NEUF, CLAUDE_CODE_REMOTE="true")
        self.assertIn("d'abord la demande seule", sortie)
        verdict = self.lancer("python3", ".socle/socle", "check", "--stage", "agent", "--only", "protege.fichiers",
                              attendu=1)
        cites = re.findall(r"doit citer `([^`]+)` et `([^`]+)`", verdict)
        self.assertIn(".socle/engine.lock", dict(cites), verdict)

        demande = re.search(r"memory/requests/D-\d+\S*\.md", self.socle("new", "request", "La mise à jour"))[0]
        ident = re.search(r"D-\d+", demande)[0]
        (self.racine / demande).write_text(DEMANDE_BONNE.replace("D-0001", ident).replace(
            "- B-0001 — le sujet du backlog qui demande d'ajouter une fonction triple au module.",
            "\n".join(f"- `{chemin}` — `{empreinte}`" for chemin, empreinte in cites)))
        self.lancer("git", "add", demande)
        self.lancer("git", "commit", "-qm", "Demande : approuver la mise à jour du socle")
        self.assertEqual(self.lancer("git", "show", "--name-only", "--format=", "HEAD").split(), [demande])
        self.lancer("git", "push", "-q", "-u", "origin", "maj")

        # Hors de GitHub, la branche par défaut n'exige pas la CI du socle :
        # les fichiers attendent la réponse de l'humain, puis se commitent
        # avec elle et se poussent (« Et maintenant »).
        self.socle("answer", ident, "valider", "--by", "Théo")
        self.lancer("git", "add", "-A")
        self.lancer("git", "commit", "-qm", "Mettre à jour le socle")
        self.lancer("git", "push", "-q")
        self.assertEqual(self.lancer("git", "status", "--porcelain"), "")
        # Un fichier que le moteur neuf ajoute, comme la référence, arrive
        # dans le projet déjà équipé, commité et poussé avec le reste (T-0422).
        poses = set(self.lancer("git", "ls-tree", "-r", "--name-only", "origin/maj", ".socle/engine/socle").split())
        neufs = {f".socle/engine/{p.relative_to(self.NEUF).as_posix()}" for p in (self.NEUF / "socle").rglob("*.md")}
        self.assertIn(".socle/engine/socle/REFERENCE.en.md", neufs)
        self.assertEqual(neufs - poses, set())
        self.assertEqual(self.lancer("git", "rev-parse", "origin/maj"), self.lancer("git", "rev-parse", "HEAD"))


class TestMiseAJourDepuisLaPremiereVersion(TestMiseAJourDeChessRejouee):
    """La même, depuis la première version numérotée. Une version dont le
    moteur est celui de la tête, juste après sa publication, n'a rien à
    mettre à jour : elle ne se rejoue pas."""

    RANG = 0

    def setUp(self):
        commits = [c for c in a_rejouer(versions_publiees(RACINE))
                   if subprocess.run(["git", "diff", "--quiet", c, "--", "engine/socle"], cwd=RACINE,
                                     env=environnement()).returncode]
        if len(commits) <= self.RANG:
            self.skipTest("aucune version numérotée publiée à ce rang n'a un autre moteur que la tête")
        self.ANCIEN = commits[self.RANG]
        super().setUp()


class TestMiseAJourDepuisLaDerniereVersion(TestMiseAJourDepuisLaPremiereVersion):
    """Et depuis la dernière publiée, quand c'en est une autre."""

    RANG = 1


class TestVersionsPubliees(unittest.TestCase):
    """Le commit qui a publié chaque version, lu dans l'historique."""

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-publiees-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        (self.racine / "engine/socle").mkdir(parents=True)
        self.git("init", "-q", "-b", "main")

    def git(self, *args: str) -> str:
        return subprocess.run(["git", *args], cwd=self.racine, env=environnement(), capture_output=True, text=True,
                              check=True).stdout.strip()

    def fusionner(self, *numeros: str) -> str:
        """Une branche d'un commit par numéro, fusionnée dans `main` ; rend
        le commit de fusion."""
        self.git("checkout", "-q", "-b", "travail")
        for i, numero in enumerate(numeros):
            (self.racine / FICHIER_DU_NUMERO).write_text(f'"""Le moteur."""\n\nVERSION = "{numero}"\n')
            (self.racine / "autre.txt").write_text(f"{numeros} {i}")
            self.git("add", "-A")
            self.git("commit", "-qm", f"{numero}")
        self.git("checkout", "-q", "main") if self.git("branch", "--list", "main") else self.git("branch", "main")
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "--allow-unrelated-histories", "-m", f"fusion {numeros}", "travail")
        self.git("branch", "-qD", "travail")
        self.git("update-ref", "refs/remotes/origin/main", "main")
        return self.git("rev-parse", "main")

    def test_le_commit_de_fusion_qui_change_le_numero_publie_la_version(self):
        self.fusionner("0.1.0")
        self.fusionner("0.2.0")
        self.assertEqual(versions_publiees(self.racine), {})
        self.assertEqual(a_rejouer({}), [])
        # Le numéro change au premier commit de la branche, et la fusion
        # publie ce qu'elle porte à la fin.
        trois = self.fusionner("0.3.0", "0.3.0")
        self.assertEqual(versions_publiees(self.racine), {(0, 3, 0): trois})
        self.assertEqual(a_rejouer(versions_publiees(self.racine)), [trois])
        # Une fusion sans numéro nouveau ne publie rien.
        self.fusionner("0.3.0")
        quatre = self.fusionner("0.4.0")
        dix = self.fusionner("0.10.0")
        publiees = versions_publiees(self.racine)
        self.assertEqual(publiees, {(0, 3, 0): trois, (0, 4, 0): quatre, (0, 10, 0): dix})
        self.assertEqual(a_rejouer(publiees), [trois, dix])


if __name__ == "__main__":
    unittest.main()
