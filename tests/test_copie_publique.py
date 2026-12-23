"""La copie publique du code d'un projet privé, où tourne la moitié longue de
sa CI (B-0518, ADR-0181). Les deux dépôts de GitHub sont ici deux dossiers :
git y mène par `insteadOf`, et tout le reste passe par les vraies commandes."""

import contextlib
import datetime
import io
import json
import os
import re
import shlex
import shutil
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import (cli, config, context as contexte, hooks, installer as installeur, language as langue, mutation,
                   public_copy as copie, private as prive, requests as demandes, selftest as autotest, state as etat,
                   utils as outils)
from socle.report import Rapport
from tests import depots_modeles
from tests.projet_d_essai import git

DEPOT = "essai/copie"
MOTIFS = ["calc.py", "tests/**", "lib/**"]
CLE = "-----BEGIN OPENSSH " + "PRIVATE KEY-----\ncle d'essai\n"
JETON = "gh" + "p_" + "a1B2" * 9


class Base(unittest.TestCase):
    """Un projet équipé, à copie publique, commité et poussé vers `origine` ;
    la copie est un dépôt nu et vide, `copie`."""

    PUBLIQUE: tuple[str, list[str]] | None = (DEPOT, MOTIFS)

    @classmethod
    def setUpClass(cls):
        cls.modele = Path(tempfile.mkdtemp(prefix="socle-copie-modele-"))
        cls.addClassCleanup(shutil.rmtree, cls.modele, ignore_errors=True)
        r = cls.modele / "projet"
        r.mkdir()
        depots_modeles.initialiser(r)
        (r / "calc.py").write_text("def double(x):\n    return 2 * x\n")
        (r / "tests").mkdir()
        (r / "tests/__init__.py").write_text("")
        (r / "tests/test_calc.py").write_text(
            "import unittest\n\nfrom calc import double\n\n\nclass T(unittest.TestCase):\n    def test_double(self):\n"
            "        self.assertEqual(double(2), 4)\n")
        (r / "notes-privees.md").write_text("Le contrat de Mistral.\n")
        depots_modeles.installer(r, publique=cls.PUBLIQUE)
        git(r, "add", "-A")
        git(r, "commit", "-qm", "Le projet d'essai", "--no-verify")
        vide = cls.modele / "vide"
        vide.mkdir()
        depots_modeles.initialiser(vide)
        reglages = [x for cle, valeur in depots_modeles.SANS_MAINTENANCE for x in ("-c", f"{cle}={valeur}")]
        for nom, source in (("origine", "projet"), ("copie", "vide")):
            git(cls.modele, "clone", "-q", "--bare", *reglages, source, nom)
        git(r, "remote", "add", "origin", "../origine")
        git(r, "fetch", "-q", "origin")

    def setUp(self):
        self.dossier = Path(tempfile.mkdtemp(prefix="socle-copie-"))
        self.addCleanup(shutil.rmtree, self.dossier, ignore_errors=True)
        for nom in ("projet", "origine", "copie"):
            shutil.copytree(self.modele / nom, self.dossier / nom, symlinks=True)
        self.racine, self.copie = self.dossier / "projet", self.dossier / "copie"
        base = f"url.{self.copie}.insteadOf"
        env = {k: v for k, v in os.environ.items() if not k.startswith(("GITHUB_", "CLAUDE", "GIT_"))}
        env.update({"GIT_CONFIG_COUNT": "2", "GIT_CONFIG_KEY_0": base, "GIT_CONFIG_VALUE_0": copie.adresse(DEPOT),
                    "GIT_CONFIG_KEY_1": base, "GIT_CONFIG_VALUE_1": copie.adresse_publique(DEPOT),
                    "HOME": str(self.dossier), "RUNNER_TEMP": str(self.dossier), "GIT_CONFIG_NOSYSTEM": "1"})
        env.pop(copie.CLE, None)
        self.env(env, clear=True)
        git(self.racine, "checkout", "-q", "-b", "travail")

    def env(self, valeurs: dict, clear: bool = False):
        p = unittest.mock.patch.dict(os.environ, valeurs, clear=clear)
        p.start()
        self.addCleanup(p.stop)

    @property
    def projet(self) -> config.Projet:
        return config.Projet.charger(self.racine)

    def ecrire(self, chemin: str, texte: str):
        p = self.racine / chemin
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texte)

    def commit(self, message: str = "essai") -> str:
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", message, "--no-verify")
        return git(self.racine, "rev-parse", "HEAD").strip()

    def politique(self, avant: str, apres: str):
        p = self.racine / ".socle/policy.toml"
        texte = p.read_text()
        self.assertIn(avant, texte)
        p.write_text(texte.replace(avant, apres))

    def socle(self, *args, racine: Path | None = None) -> tuple[int, str]:
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(sortie):
            code = cli.main(["--root", str(racine or self.racine), *args])
        return code, sortie.getvalue()

    def branches(self) -> dict[str, str]:
        return copie.references(self.racine, str(self.copie))

    def envoyer(self, principale: bool = False) -> str:
        """La copie du dernier commit, poussée ; rend l'empreinte de son arbre."""
        copie.envoyer(self.projet, CLE, principale)
        return copie.arbre(self.projet)

    def eprouver(self, arbre: str, statut: str = "success", note: str = "", journal: str = "tout passe\n") -> str:
        """Le verdict, rendu depuis un clone de la copie comme par sa CI."""
        tete = self.branches()[copie.A_EPROUVER + arbre]
        clone = self.dossier / f"clone-{len(list(self.dossier.iterdir()))}"
        git(self.dossier, "clone", "-q", "--depth=1", "-b", copie.A_EPROUVER + arbre, f"file://{self.copie}", clone.name)
        (self.dossier / "socle.log").write_text(journal)
        if note:
            (self.dossier / "socle-selftest").write_text(note)
        with unittest.mock.patch.dict(os.environ, {
                "GITHUB_REF_NAME": copie.A_EPROUVER + arbre, "GITHUB_SHA": tete, "GITHUB_REPOSITORY": DEPOT,
                "GITHUB_SERVER_URL": "https://github.com", "GITHUB_RUN_ID": "7"}):
            code, sortie = self.socle("public-copy", "report", "--status", statut, racine=clone)
        self.assertEqual(code, 0, sortie)
        return sortie


class TestCeQuiPart(Base):
    """L'arbre exact qui devient public."""

    def test_l_arbre_ne_porte_que_les_motifs_le_moteur_et_un_workflow(self):
        self.ecrire("tests/CLAUDE.md", "Des instructions rangées avec les tests.\n")
        self.ecrire("lib/.claude/settings.json", "{}\n")
        self.ecrire(".github/workflows/autre.yml", "name: autre\n")
        self.commit()
        arbre = copie.arbre(self.projet)
        fichiers = outils.fichiers_a(self.racine, arbre)
        moteur = [f for f in fichiers if f.startswith(".socle/engine/")]
        self.assertGreater(len(moteur), 40)
        self.assertEqual(sorted(set(fichiers) - set(moteur)), [
            copie.WORKFLOW, ".socle/adapter.toml", ".socle/engine.lock", ".socle/socle", "calc.py",
            "tests/__init__.py", "tests/test_calc.py"])
        # Le lanceur garde son droit d'exécution, comme dans le projet.
        self.assertIn("100755", git(self.racine, "ls-tree", arbre, ".socle/socle"))

    def test_l_index_du_projet_ne_bouge_pas(self):
        self.ecrire("calc.py", "def double(x):\n    return x + x\n")
        git(self.racine, "add", "calc.py")
        avant = git(self.racine, "status", "--porcelain")
        copie.arbre(self.projet)
        self.assertEqual(git(self.racine, "status", "--porcelain"), avant)

    def test_l_empreinte_ne_suit_que_ce_qui_part(self):
        """Un commit de mémoire garde l'empreinte, et donc son verdict ; un
        changement de code en a une autre. La politique est celle du commit."""
        avant = copie.arbre(self.projet)
        self.ecrire("memory/active.md", (self.racine / "memory/active.md").read_text() + "\nUn mot.\n")
        premier = self.commit()
        self.assertEqual(copie.arbre(self.projet), avant)
        self.ecrire("calc.py", "def double(x):\n    return x + x\n")
        self.commit()
        self.assertNotEqual(copie.arbre(self.projet), avant)
        self.politique('"lib/**"', '"docs/**"')
        self.assertEqual(copie.arbre(self.projet, premier), avant)

    def test_la_branche_d_un_projet_dit_ce_qu_elle_ajoute(self):
        """`premiers_departs` : ce qu'un push rendrait public pour la première
        fois, un fichier nouveau comme une liste élargie."""
        base = git(self.racine, "rev-parse", "HEAD").strip()
        self.assertEqual(copie.premiers_departs(self.projet, base), [])
        self.ecrire("lib/neuf.py", "X = 1\n")
        self.ecrire("prive/plan.md", "Un plan.\n")
        self.commit()
        self.assertEqual(copie.premiers_departs(self.projet, base), ["lib/neuf.py"])
        self.politique('"lib/**"', '"lib/**",\n  "prive/**"')
        self.commit()
        self.assertEqual(copie.premiers_departs(self.projet, base), ["lib/neuf.py", "prive/plan.md"])
        # Sans copie à la base, tout ce que le projet publie est nouveau.
        self.assertIn("calc.py", copie.premiers_departs(self.projet, None))

    def test_ce_qui_part_se_relit_en_entier(self):
        """Une fuite se cherche dans tout ce qui part, le fichier inchangé
        compris, et le nom d'un fichier ; ce qui reste privé s'écrit librement."""
        self.assertEqual(copie.fuites(self.projet), [])
        self.ecrire("lib/mistral.py", "X = 1\n")
        self.ecrire("lib/cle.py", f"JETON = '{JETON}'\n")
        self.ecrire("lib/image.bin", "\0" * 10 + "Mistral\n")
        self.commit()
        prive.ajouter_terme(self.racine, "Mistral")
        self.commit()
        self.assertEqual([c for c, _ in copie.fuites(self.projet)], ["lib/cle.py", "lib/mistral.py"])
        textes = " ".join(f for _, f in copie.fuites(self.projet))
        self.assertNotIn("Mistral", textes)
        self.assertNotIn(JETON, textes)

    def test_chaque_forme_de_secret(self):
        for secret in (CLE, "-----BEGIN " + "PRIVATE KEY-----", JETON, "github_" + "pat_" + "a" * 60,
                       "gl" + "pat-" + "a" * 20, "AK" + "IA" + "A1" * 8, "AI" + "za" + "b" * 35,
                       "xox" + "b-" + "1" * 24, "sk-" + "ant-" + "c" * 24):
            self.assertTrue(copie.SECRET.search(f"x = '{secret}'"), secret)
        for texte in ("-----BEGIN PUBLIC KEY-----", "ghp_court", "sk-learn-pipeline-example-with-a-long-name", "AKIA"):
            self.assertFalse(copie.SECRET.search(texte), texte)

    def test_le_controle_des_termes_juge_ce_qui_part_et_rien_d_autre(self):
        """Un projet à copie déclarée nomme librement un client dans un
        dossier qui reste privé (ADR-0181, point 4)."""
        prive.ajouter_terme(self.racine, "Mistral")
        base = self.commit()
        self.ecrire("notes-privees.md", "Le contrat de Mistral avance.\n")
        self.ecrire("lib/client.py", "NOM = 'Mistral'\n")
        r = Rapport()
        prive.controle_fuites(contexte.Contexte(self.projet, etage="agent", base=base), r)
        self.assertEqual([c.chemin for c in r.erreurs()], ["lib/client.py"])
        self.assertTrue(copie.peut_devenir_public(self.projet, "lib/client.py"))
        self.assertFalse(copie.peut_devenir_public(self.projet, "notes-privees.md"))
        outil = {"file_path": str(self.racine / "notes-privees.md"), "content": "Mistral signe.\n"}
        self.assertIsNone(hooks._fuite_outil(self.projet, "Write", outil))
        outil["file_path"] = str(self.racine / "lib/b.py")
        self.assertIn("fuite", hooks._fuite_outil(self.projet, "Write", outil))

    def test_files_montre_la_liste_avant_qu_elle_ne_soit_approuvee(self):
        """La politique de l'arbre de travail, pas encore commitée."""
        self.ecrire("docs/guide.md", "Le guide.\n")
        self.commit()
        self.politique('"lib/**"', '"docs/**"')
        code, sortie = self.socle("public-copy", "files")
        self.assertEqual(code, 0, sortie)
        self.assertNotIn("ne désigne aucun fichier", sortie)
        self.assertIn("4 fichier(s) du projet partent dans essai/copie", sortie)
        self.assertIn("  docs/guide.md\n", sortie)
        self.assertNotIn("notes-privees", sortie)
        self.politique('"docs/**"', '"doc/**"')
        self.assertIn("Le motif « doc/** » ne désigne aucun fichier.", self.socle("public-copy", "files")[1])
        self.politique('"doc/**"', '"memory/**"')
        code, sortie = self.socle("public-copy", "files")
        self.assertEqual(code, 1)
        self.assertIn("couvre `memory/canonical.md`, qui ne part jamais", sortie)


class TestPerimetre(Base):
    """`copie.perimetre` : une section que la copie peut suivre."""

    def constats(self) -> Rapport:
        r = Rapport()
        copie.controle_perimetre(contexte.Contexte(self.projet, etage="agent"), r)
        return r

    def test_une_section_juste_passe(self):
        self.assertEqual(self.constats().constats, [])

    def test_un_motif_qui_couvre_ce_qui_ne_part_jamais(self):
        for motif in ("**", "**/*.md", "*.md", "memory/**", ".socle/**", ".claude/**", ".github/**", "AGENTS.md",
                      ".github/workflows/socle.yml"):
            projet = self.projet
            projet.politique[copie.SECTION] = {"repo": DEPOT, "paths": ["calc.py", motif]}
            self.assertEqual(len(copie.fautes(projet, [])), 1, motif)
        for motif in ("README.md", "src/**", "docs/**/*.md", ".socle/adapter.toml"):
            projet.politique[copie.SECTION] = {"repo": DEPOT, "paths": [motif]}
            self.assertEqual(copie.fautes(projet, []), [], motif)

    def test_un_depot_ou_une_liste_illisibles(self):
        projet = self.projet
        for section in ({}, {"repo": "https://github.com/a/b", "paths": ["x"]}, {"repo": DEPOT}, {"repo": 3, "paths": ["x"]},
                        {"repo": DEPOT, "paths": []}, {"repo": DEPOT, "paths": ["x", 3]}, {"repo": DEPOT, "paths": "x"}, "x"):
            projet.politique[copie.SECTION] = section
            self.assertTrue(copie.fautes(projet, []), section)
            self.assertTrue(copie.declaree(projet))

    def test_le_depot_du_projet_lui_meme(self):
        """La copie y remplacerait la branche principale du projet."""
        projet = self.projet
        projet.politique["human"] = {"repo_url": "https://github.com/Essai/Copie"}
        self.assertIn("lui-même", copie.fautes(projet, [])[0])

    def test_la_ci_posee_est_celle_qui_pousse_la_copie(self):
        self.ecrire(installeur.CI_DU_SOCLE, "name: Socle\n")
        self.assertIn("ne la pousse pas", self.constats().erreurs()[0].message)

    def test_une_ci_qui_pousse_une_copie_que_la_politique_ne_declare_plus(self):
        self.politique("[public_copy]", "[autre]")
        self.assertFalse(copie.declaree(self.projet))
        self.assertIn("ne déclare plus", self.constats().erreurs()[0].message)

    def test_la_fuite_se_dit_par_le_controle(self):
        self.ecrire("lib/cle.py", f"JETON = '{JETON}'\n")
        self.commit()
        r = Rapport()
        copie.controle_fuites_de_la_copie(contexte.Contexte(self.projet), r)
        self.assertEqual([c.chemin for c in r.erreurs()], ["lib/cle.py"])


class TestEnvoi(Base):
    """`socle ci --copy` : les contrôles, puis la copie."""

    def ci(self, ref: str = "refs/heads/travail", cle: str = CLE) -> tuple[int, str]:
        evenement = self.dossier / "evenement.json"
        evenement.write_text(json.dumps({"repository": {"default_branch": "main"}}))
        with unittest.mock.patch.dict(os.environ, {"GITHUB_REF": ref, "GITHUB_EVENT_PATH": str(evenement), copie.CLE: cle}):
            return self.socle("ci", "--copy", "--base", "")

    def test_la_premiere_copie_d_un_depot_vide(self):
        """`main` d'abord, que GitHub prend pour la branche par défaut ; puis la
        branche à éprouver, un commit sans parent qui ne dit rien du projet."""
        code, sortie = self.ci()
        self.assertEqual(code, 0, sortie)
        arbre = copie.arbre(self.projet)
        self.assertEqual(sorted(self.branches()), [copie.A_EPROUVER + arbre, "main"])
        commit = git(self.copie, "cat-file", "-p", copie.A_EPROUVER + arbre)
        self.assertIn(f"tree {arbre}\n", commit)
        self.assertNotIn("parent", commit)
        self.assertIn("author socle <socle@copy.invalid>", commit)
        self.assertNotIn("Le projet d'essai", commit)
        self.assertNotIn(git(self.racine, "rev-parse", "HEAD").strip(), commit + sortie)
        # Rien des étapes de l'adaptateur ni de l'auto-test n'a tourné ici.
        self.assertNotIn("verify.tests", sortie)
        self.assertIn("copie.envoi", sortie)

    def test_la_branche_principale_de_la_copie_suit_celle_du_projet(self):
        self.ci()
        avant = self.branches()["main"]
        self.ecrire("calc.py", "def double(x):\n    return x + x\n")
        self.commit()
        copie.envoyer(self.projet, CLE, principale=False)
        self.assertEqual(self.branches()["main"], avant)
        copie.envoyer(self.projet, CLE, principale=True)
        self.assertEqual(git(self.copie, "rev-parse", "main^{tree}").strip(), copie.arbre(self.projet))

    def test_un_contenu_deja_vert_ne_se_rejoue_pas(self):
        arbre = self.envoyer()
        self.eprouver(arbre)
        self.assertIn("rien à rejouer", copie.envoyer(self.projet, CLE, False))
        self.assertNotIn(copie.A_EPROUVER + arbre, self.branches())

    def test_un_contenu_rouge_se_rejoue(self):
        arbre = self.envoyer()
        self.eprouver(arbre, "failure")
        self.envoyer()
        self.assertIn(copie.A_EPROUVER + arbre, self.branches())

    def test_une_epreuve_en_cours_ne_repart_pas_du_debut(self):
        """Un push de mémoire seule, pendant que les tests tournent. Une
        branche plus vieille que ce que GitHub laisse durer se relance."""
        nom = copie.A_EPROUVER + self.envoyer()
        avant = self.branches()[nom]
        self.ecrire("memory/active.md", (self.racine / "memory/active.md").read_text() + "\nUn mot.\n")
        self.commit()
        self.assertIn("tournent déjà", copie.envoyer(self.projet, CLE, False))
        self.assertEqual(self.branches()[nom], avant)
        with unittest.mock.patch.object(copie, "DUREE_D_UNE_EPREUVE", -1), \
                unittest.mock.patch.dict(copie.AUTEUR, {"GIT_COMMITTER_DATE": "2026-12-24T00:00:00Z"}):
            self.assertIn("poussé(s) dans", copie.envoyer(self.projet, CLE, False))
        self.assertNotEqual(self.branches()[nom], avant)

    def test_un_controle_rouge_ne_la_retient_pas(self):
        self.ecrire("docs/guide.md", "Voir [rien](absent.md).\n")
        self.commit()
        code, sortie = self.ci()
        self.assertEqual(code, 1)
        self.assertIn("ECHEC — 1 contrôle(s) : memoire.references", sortie)
        self.assertIn(copie.A_EPROUVER + copie.arbre(self.projet), self.branches())

    def test_ce_qui_decide_de_ce_qui_devient_public_la_retient(self):
        """La politique changée sans validation, une fuite : rien ne part."""
        def liste_elargie():
            self.politique('"lib/**"', '"notes-privees.md"')

        def secret():
            self.ecrire("lib/cle.py", f"JETON = '{JETON}'\n")

        depart = git(self.racine, "rev-parse", "HEAD").strip()
        for changer, controle in ((liste_elargie, "protege.fichiers"), (secret, "copie.fuites")):
            git(self.racine, "reset", "-q", "--hard", depart)
            changer()
            self.commit()
            code, sortie = self.ci()
            self.assertEqual(code, 1)
            self.assertIn(f"rien n'est parti dans la copie publique : {controle} en échec", sortie)
            self.assertEqual(self.branches(), {})

    def test_l_adoption_ne_laisse_rien_partir(self):
        """Un constat toléré n'est plus une erreur du rapport : l'envoi rejuge."""
        self.ecrire("lib/cle.py", f"JETON = '{JETON}'\n")
        self.commit()
        self.assertEqual(copie.ce_qui_retient(self.projet, Rapport()), ["copie.fuites"])
        self.politique('"lib/**"', '"**"')
        self.assertEqual(copie.ce_qui_retient(self.projet, Rapport()), ["copie.perimetre"])

    def test_sans_cle_ou_sans_depot_la_ci_dit_quoi_faire(self):
        code, sortie = self.ci(cle="")
        self.assertEqual(code, 1)
        self.assertIn(f"le secret `{copie.CLE}` manque", sortie)
        shutil.rmtree(self.copie)
        code, sortie = self.ci()
        self.assertEqual(code, 1)
        self.assertIn("n'a pas pu être poussée dans essai/copie", sortie)

    def test_la_cle_ne_reste_pas_dans_l_environnement_des_controles(self):
        vues = []
        vrai = contexte.executer

        def executer(*args, **kw):
            vues.append(os.environ.get(copie.CLE))
            return vrai(*args, **kw)

        with unittest.mock.patch.object(contexte, "executer", executer):
            self.ci()
        self.assertEqual(vues, [None])

    def test_la_cle_s_ecrit_le_temps_d_un_push(self):
        with copie._acces("ligne 1\r\nligne 2") as env:
            fichier = Path(env["GIT_SSH_COMMAND"].split()[2])
            self.assertEqual(fichier.read_text(), "ligne 1\nligne 2\n")
            self.assertEqual(fichier.stat().st_mode & 0o777, 0o600)
        self.assertFalse(fichier.exists())

    def test_sans_copie_declaree(self):
        self.politique("[public_copy]", "[autre]")
        r = Rapport()
        copie.envoi_en_ci(self.projet, r, CLE, False)
        self.assertIn("ne déclare pas", r.erreurs()[0].message)
        code, sortie = self.socle("public-copy", "result")
        self.assertEqual(code, 2)
        self.assertIn("n'a pas de copie publique", sortie)


class TestEpreuve(Base):
    """La CI de la copie : ses étapes, son auto-test, son verdict."""

    def clone(self, arbre: str) -> Path:
        git(self.dossier, "clone", "-q", "--depth=1", "-b", copie.A_EPROUVER + arbre, f"file://{self.copie}", "ici")
        return self.dossier / "ici"

    def jouer(self, clone: Path, reussi: bool = True) -> tuple[int, str, int]:
        essai = Rapport()
        if not reussi:
            essai.erreur("selftest", "un défaut non attrapé")
        with unittest.mock.patch.object(autotest, "executer", return_value=essai) as faux:
            code, sortie = self.socle("public-copy", "run", racine=clone)
        return code, sortie, faux.call_count

    def test_les_etapes_tournent_sans_la_politique_ni_la_memoire(self):
        clone = self.clone(self.envoyer())
        self.assertFalse((clone / "memory").exists() or (clone / ".socle/policy.toml").exists())
        code, sortie, autotests = self.jouer(clone)
        self.assertEqual((code, autotests), (0, 1), sortie)
        self.assertIn("verify.tests", sortie)
        self.assertEqual((self.dossier / "socle-selftest").read_text(), copie.moteur_eprouve(self.projet))

    def test_un_test_rouge_echoue(self):
        self.ecrire("calc.py", "def double(x):\n    return 3 * x\n")
        self.commit()
        code, sortie, _ = self.jouer(self.clone(self.envoyer()))
        self.assertEqual(code, 1)
        self.assertIn("ECHEC — 1 contrôle(s) : verify.tests", sortie)

    def test_l_autotest_ne_se_joue_qu_une_fois_par_moteur(self):
        arbre = self.envoyer()
        clone = self.clone(arbre)
        self.assertEqual(self.jouer(clone, reussi=False)[0], 1)
        self.assertFalse((self.dossier / "socle-selftest").exists(), "un auto-test rouge n'éprouve pas le moteur")
        self.eprouver(arbre, note=copie.moteur_eprouve(self.projet))
        self.assertIn(copie.moteur_eprouve(self.projet), self.branches())
        code, sortie, autotests = self.jouer(clone)
        self.assertEqual((code, autotests), (0, 0), sortie)
        self.assertIn("ce moteur a déjà passé dans la copie", sortie)

    def test_le_verdict_remplace_la_branche_a_eprouver(self):
        arbre = self.envoyer()
        self.eprouver(arbre, "failure")
        self.assertEqual(sorted(self.branches()), ["main", copie.ROUGE + arbre])
        self.envoyer()
        self.eprouver(arbre)
        self.assertEqual(sorted(self.branches()), [copie.VERTE + arbre, "main"])
        verdict = json.loads(git(self.copie, "show", f"{copie.VERTE}{arbre}:verdict.json"))
        self.assertEqual(verdict, {"status": "success", "url": "https://github.com/essai/copie/actions/runs/7"})

    def test_un_travail_annule_sans_suite_est_rouge(self):
        """Annulé par le délai de GitHub : sans verdict, l'agent attendrait."""
        arbre = self.envoyer()
        self.eprouver(arbre, "cancelled")
        self.assertIn(copie.ROUGE + arbre, self.branches())

    def test_une_epreuve_que_la_suivante_remplace_ne_dit_rien(self):
        arbre = self.envoyer()
        nom = copie.A_EPROUVER + arbre
        with unittest.mock.patch.dict(os.environ, {"GITHUB_REF_NAME": nom, "GITHUB_SHA": "0" * 40}), \
                unittest.mock.patch.object(copie, "_menage"):
            git(self.racine, "remote", "set-url", "origin", str(self.copie))
            dit = copie.rendre_verdict(self.projet, "cancelled", self.dossier / "absent", self.dossier / "absent")
        self.assertIn("plus récente", dit)
        self.assertEqual(sorted(self.branches()), [nom, "main"])

    def test_une_preparation_ratee_se_dit(self):
        arbre = self.envoyer()
        clone = self.clone(arbre)
        with unittest.mock.patch.dict(os.environ, {
                "GITHUB_REF_NAME": copie.A_EPROUVER + arbre, "GITHUB_SHA": self.branches()[copie.A_EPROUVER + arbre],
                "GITHUB_REPOSITORY": DEPOT, "GITHUB_SERVER_URL": "https://github.com", "GITHUB_RUN_ID": "8"}):
            self.assertEqual(self.socle("public-copy", "report", "--status", "failure", racine=clone)[0], 0)
        self.assertIn("avant les étapes du socle", git(self.copie, "show", f"{copie.ROUGE}{arbre}:log.txt"))

    def test_le_menage_retire_les_vieilles_branches(self):
        arbre = self.envoyer()
        self.eprouver(arbre, note=copie.moteur_eprouve(self.projet))
        git(self.racine, "remote", "set-url", "origin", str(self.copie))
        self.assertEqual(copie._menage(self.racine), [])
        plus_tard = datetime.datetime.now().timestamp() + (copie.JOURS_GARDES + 1) * 86400
        self.assertEqual(sorted(copie._menage(self.racine, plus_tard)),
                         sorted([copie.VERTE + arbre, copie.moteur_eprouve(self.projet)]))
        self.assertEqual(list(self.branches()), ["main"])


class TestRetour(Base):
    """`socle public-copy result` : le verdict des deux moitiés."""

    def gh(self, execution: dict | None, travaux: list[dict] = ()):
        """L'API de GitHub du dépôt privé : une exécution, et ses travaux."""
        self.politique("[human]\n", '[human]\nrepo_url = "https://github.com/essai/projet"\n')
        self.commit()

        def api(racine, chemin):
            self.assertTrue(chemin.startswith("repos/essai/projet/actions/"), chemin)
            if chemin.endswith("/jobs"):
                return {"jobs": list(travaux)}, ""
            return {"workflow_runs": [execution] if execution else []}, ""

        p = unittest.mock.patch.object(mutation, "_gh_api", api)
        p.start()
        self.addCleanup(p.stop)

    def resultat(self, *args) -> tuple[int, str]:
        return self.socle("public-copy", "result", "HEAD", *args)

    def test_verte_seulement_si_les_deux_moities_le_sont(self):
        self.gh({"id": 1, "status": "completed", "conclusion": "success", "html_url": "https://lien/1"})
        self.assertEqual(self.resultat()[0], copie.CODES[copie.ABSENTE])
        arbre = self.envoyer()
        code, sortie = self.resultat()
        self.assertEqual(code, copie.CODES[copie.EN_COURS])
        self.assertIn("CI en cours", sortie)
        self.eprouver(arbre)
        code, sortie = self.resultat()
        self.assertEqual(code, 0, sortie)
        self.assertIn("CI VERTE", sortie)

    def test_rouge_dans_la_copie_avec_la_fin_du_journal(self):
        self.gh({"id": 1, "status": "completed", "conclusion": "success"})
        journal = "".join(f"ligne {i}\n" for i in range(copie.LIGNES_DU_JOURNAL + 50)) + "FAIL: test_double\n"
        self.eprouver(self.envoyer(), "failure", journal=journal)
        code, sortie = self.resultat()
        self.assertEqual(code, 1)
        self.assertIn("CI ROUGE", sortie)
        self.assertIn("https://github.com/essai/copie/actions/runs/7", sortie)
        self.assertIn("  FAIL: test_double", sortie)
        self.assertNotIn("ligne 10\n", sortie)

    def test_rouge_dans_le_depot_prive(self):
        self.gh({"id": 1, "status": "completed", "conclusion": "failure", "html_url": "https://lien/1"},
                [{"steps": [{"name": "Socle"}]}])
        self.eprouver(self.envoyer())
        code, sortie = self.resultat()
        self.assertEqual(code, 1)
        self.assertIn("les contrôles ont échoué, https://lien/1", sortie)

    def test_les_minutes_epuisees_se_disent_sans_attendre(self):
        """GitHub refuse de lancer le travail : il échoue sans une étape."""
        self.gh({"id": 1, "status": "completed", "conclusion": "failure", "html_url": "https://lien/1"}, [{"steps": []}])
        with unittest.mock.patch.object(copie, "_patienter", side_effect=AssertionError("il n'y a rien à attendre")):
            code, sortie = self.resultat("--wait")
        self.assertEqual(code, copie.CODES[copie.ABSENTE])
        self.assertIn("minutes gratuites du mois", sortie)
        self.assertIn(copie._retour_des_minutes(), sortie)

    def test_le_premier_du_mois_suivant(self):
        jour = lambda *d: datetime.datetime(*d, tzinfo=datetime.timezone.utc)
        self.assertEqual(copie._retour_des_minutes(jour(2026, 12, 23)), "2027-01-01")
        self.assertEqual(copie._retour_des_minutes(jour(2026, 11, 30)), "2026-12-01")

    def test_un_commit_pas_encore_lance(self):
        self.gh(None)
        code, sortie = self.resultat()
        self.assertEqual(code, copie.CODES[copie.ABSENTE])
        self.assertIn("aucune CI pour", sortie)
        self.assertEqual(self.socle("public-copy", "result", "absent")[0], 2)

    def test_une_copie_ou_une_api_illisibles_ne_font_pas_une_ci_verte(self):
        self.gh({"id": 1, "status": "completed", "conclusion": "success"})
        shutil.rmtree(self.copie)
        code, sortie = self.resultat()
        self.assertEqual(code, copie.CODES[copie.ILLISIBLE])
        self.assertIn("copie publique illisible", sortie)
        with unittest.mock.patch.object(mutation, "_gh_api", return_value=(None, "gh a échoué")):
            self.assertEqual(copie.moitie_privee(self.projet, "0" * 40).etat, copie.ILLISIBLE)

    def test_sans_github_la_moitie_privee_ne_se_lit_pas(self):
        self.assertEqual(copie.moitie_privee(self.projet, "0" * 40).etat, copie.ILLISIBLE)

    def test_le_bilan_de_chaque_paire(self):
        P, E, C, A, I = copie.PASSE, copie.ECHOUE, copie.EN_COURS, copie.ABSENTE, copie.ILLISIBLE
        for privee, publique, attendu in ((P, P, P), (E, C, E), (C, E, E), (C, A, C), (P, C, C), (C, P, C), (P, A, A),
                                          (A, C, A), (A, P, A), (A, E, E), (P, I, I), (I, P, I), (I, E, E)):
            self.assertEqual(copie.bilan(copie.Moitie(privee), copie.Moitie(publique)).etat, attendu, (privee, publique))

    def attendre(self, etats: list[str], **bornes) -> tuple[str, int]:
        """L'attente, une horloge d'une minute par tour : l'état rendu, et le
        nombre de tours."""
        suite, horloge = iter(etats), iter(range(0, 100000, 60))
        with unittest.mock.patch.object(copie, "moitie_privee", lambda *a: copie.Moitie(next(suite))), \
                unittest.mock.patch.object(copie, "moitie_publique", lambda *a: copie.Moitie(copie.PASSE)), \
                unittest.mock.patch.object(copie.time, "monotonic", lambda: next(horloge)), \
                unittest.mock.patch.object(copie, "_patienter"):
            rendu = copie.resultat(self.projet, "0" * 40, **bornes)
        return rendu.etat, len(etats) - len(list(suite))

    def test_l_attente(self):
        P, C, A = copie.PASSE, copie.EN_COURS, copie.ABSENTE
        self.assertEqual(self.attendre([A, C, C, P, P], attendre=5400), (P, 4))
        self.assertEqual(self.attendre([C] * 9, attendre=300), (C, 5))
        self.assertEqual(self.attendre([A] * 9, attendre=5400, grace=180), (A, 4))
        # Une lecture ratée au milieu n'arrête pas l'attente.
        self.assertEqual(self.attendre([C, C, C, C, copie.ILLISIBLE, C, P], attendre=5400, grace=180), (P, 7))

    def test_l_etat_dit_les_deux_moities(self):
        self.envoyer()
        with unittest.mock.patch.object(etat, "_ligne_ci", return_value="Socle : success sur 1234567"):
            lignes = [l for _, bloc in etat._git(self.racine, self.projet) for l in bloc]
            self.assertIn("CI       : Socle : success sur 1234567 ; copie publique : les tests tournent", lignes)
            self.politique("[public_copy]", "[autre]")
            lignes = [l for _, bloc in etat._git(self.racine, self.projet) for l in bloc]
            self.assertIn("CI       : Socle : success sur 1234567", lignes)

    def test_en_un_mot_ne_lit_pas_le_journal(self):
        self.eprouver(self.envoyer(), "failure")
        self.assertEqual(copie.en_un_mot(self.projet), "les tests ont ÉCHOUÉ")
        self.assertEqual(git(self.racine, "for-each-ref", "refs/socle"), "")


class TestAvantLePush(Base):
    """Le hook avant push dit ce qui deviendrait public pour la première fois."""

    def pousser(self) -> str:
        sortie = io.StringIO()
        with contextlib.redirect_stderr(sortie), unittest.mock.patch("sys.stdin", io.StringIO("")), \
                unittest.mock.patch("socle.verification.etapes_rapides"):
            code = hooks.git_pre_push(self.projet)
        self.assertEqual(code, 0, sortie.getvalue())
        return sortie.getvalue()

    def test_un_fichier_nouveau_se_dit_et_rien_sinon(self):
        self.assertNotIn("pour la première fois", self.pousser())
        self.ecrire("lib/a.txt", "a\n")
        self.commit()
        self.assertIn("1 fichier(s) partent pour la première fois dans la copie publique essai/copie : lib/a.txt.",
                      self.pousser())

    def test_il_dit_comment_lire_la_ci_en_deux_moities(self):
        self.assertIn("par `python3 .socle/socle public-copy result --wait`", self.pousser())
        self.politique("[public_copy]", "[autre]")
        self.assertNotIn("copie publique", self.dit_de_la_copie())

    def dit_de_la_copie(self) -> str:
        sortie = io.StringIO()
        with contextlib.redirect_stderr(sortie):
            hooks._dire_la_copie_publique(self.projet, None, "HEAD")
        return sortie.getvalue()

    def test_au_dela_de_quinze_le_reste_se_compte(self):
        for i in range(17):
            self.ecrire(f"lib/{i:02d}.txt", "a\n")
        self.commit()
        self.assertIn("lib/14.txt et 2 autre(s).", self.pousser())


class TestMiseEnPlaceDuGuide(Base):
    """La mise en place que dit le guide, sur un projet déjà équipé : ses
    commandes, l'accord de l'humain, puis le premier push."""

    PUBLIQUE = None

    @staticmethod
    def commandes(nom: str, titre: str) -> list[str]:
        """Celles des blocs de code de la page, dans leur ordre."""
        guide = (Path(copie.__file__).parent / nom).read_text(encoding="utf-8")
        page = guide.split(f"**{titre}**", 1)[1].split("\n## ", 1)[0]
        return [c for bloc in re.findall(r"(?ms)^```sh\n(.*?)^```", page) for c in bloc.splitlines()]

    def test_les_deux_guides_disent_les_memes_commandes(self):
        francais = self.commandes("HELP.md", "Une copie publique pour la CI d'un projet privé.")
        anglais = self.commandes("HELP.en.md", "A public copy for the CI of a private project.")
        self.assertEqual(len(francais), 3)
        self.assertEqual([re.sub(r"<[^>]+>|socle, [^\"]+|socle-cop\w+", "…", c) for c in francais],
                         [re.sub(r"<[^>]+>|socle, [^\"]+|socle-cop\w+", "…", c) for c in anglais])

    def test_de_la_liste_au_premier_push(self):
        installer, montrer, _ = self.commandes("HELP.md", "Une copie publique pour la CI d'un projet privé.")
        commande = installer.replace("<propriétaire>/<nom>", DEPOT).replace('"src/**,tests/**"', '"calc.py,tests/**"')
        self.assertNotRegex(commande, r"<[^>]+>")
        for c in (commande, montrer):
            self.assertIsNone(hooks.refus_bash(self.projet, c), "l'agent doit pouvoir la lancer")
        with unittest.mock.patch.object(installeur, "_audit", return_value=(0, [])):
            code, sortie = self.socle(*shlex.split(commande.replace("--target .", f"--target {self.racine}"))[2:])
        self.assertEqual(code, 0, sortie)
        self.assertIn("un changement protégé à approuver", sortie)
        code, sortie = self.socle(*shlex.split(montrer)[2:])
        self.assertEqual(code, 0, sortie)
        self.assertIn("3 fichier(s) du projet partent dans essai/copie", sortie)
        # Sans l'accord de l'humain, rien ne part.
        ci = lambda: self.socle("ci", "--copy", "--base", "")
        self.env({copie.CLE: CLE, "GITHUB_REF": "refs/heads/travail"})
        lignes = "\n".join(cli.lignes_d_empreinte(self.projet))
        self.commit("La copie, pas encore approuvée")
        self.assertIn("protege.fichiers en échec", ci()[1])
        self.assertEqual(self.branches(), {})
        chemin = self.racine / "memory/requests/D-0001-la-copie.md"
        chemin.write_text("<!-- socle: couche=demandes zone=publique -->\n# D-0001 — Publier une copie du code\n\n"
                          f"> date : 2026-12-23\n\n{lignes}\n\n## Réponses possibles\n\n- `valider` — d'accord.\n"
                          "- `contexte-insuffisant` — réécrire.\n")
        d = next(x for x in demandes.toutes(self.racine) if x.id == "D-0001")
        demandes.ecrire_reponse(self.racine, d, "valider", "", "Théo", "2026-12-23", canal="conversation", citation="Oui")
        self.commit("D-0001 validée")
        os.environ[copie.CLE] = CLE
        code, sortie = ci()
        self.assertEqual(code, 0, sortie)
        self.assertEqual(sorted(self.branches()), [copie.A_EPROUVER + copie.arbre(self.projet), "main"])


class TestInstalleur(unittest.TestCase):
    """L'installeur déclare la copie et pose la CI en deux moitiés."""

    MUTATION = '\n[capabilities.mutation]\ncommand = "mutmut run {module}"\nparser = "mutmut"\n'

    def setUp(self):
        self.racine = Path(tempfile.mkdtemp(prefix="socle-copie-pose-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        depots_modeles.initialiser(self.racine)
        (self.racine / "calc.py").write_text("X = 1\n")

    def lire(self, chemin: str) -> str:
        return (self.racine / chemin).read_text()

    def test_un_projet_sans_copie_garde_sa_ci(self):
        depots_modeles.installer(self.racine)
        ci = self.lire(installeur.CI_DU_SOCLE)
        self.assertIn("  pull_request:\n", ci)
        self.assertNotIn("--copy", ci)
        self.assertNotIn("public_copy", self.lire(".socle/policy.toml"))

    def test_la_copie_se_declare_sur_un_projet_deja_equipe(self):
        depots_modeles.installer(self.racine)
        avant = self.lire(".socle/policy.toml")
        depots_modeles.installer(self.racine, publique=(DEPOT, ["calc.py"]))
        apres = self.lire(".socle/policy.toml")
        self.assertTrue(apres.startswith(avant.rstrip("\n")), "le reste de la politique n'a pas bougé")
        self.assertEqual(config.lire_toml(apres)["public_copy"], {"repo": DEPOT, "paths": ["calc.py"]})
        ci = self.lire(installeur.CI_DU_SOCLE)
        self.assertNotIn("pull_request:\n", ci)
        self.assertIn('ci --copy --base "$BASE"', ci)
        self.assertIn("secrets." + copie.CLE, ci)
        # Relancé sans l'option, il garde la section et la CI.
        depots_modeles.installer(self.racine)
        self.assertEqual(self.lire(".socle/policy.toml"), apres)
        self.assertEqual(self.lire(installeur.CI_DU_SOCLE), ci)

    def test_la_section_se_recrit_a_sa_place(self):
        texte = '[human]\nname = "T"\n\n[public_copy]\nrepo = "a/b"\npaths = [\n  "x",\n]\n\n[agents]\nclaude_code = true\n'
        rendu = installeur.politique_de_la_copie(texte, DEPOT, ["src/**"])
        self.assertEqual(config.lire_toml(rendu), {"human": {"name": "T"}, "agents": {"claude_code": True},
                                                   "public_copy": {"repo": DEPOT, "paths": ["src/**"]}})
        self.assertEqual(installeur.politique_de_la_copie(rendu, DEPOT, ["src/**"]), rendu)

    def test_une_copie_fautive_n_ecrit_rien(self):
        for depot, motifs in (("https://github.com/a/b", ["src/**"]), (DEPOT, ["**"])):
            sortie = io.StringIO()
            with contextlib.redirect_stderr(sortie), contextlib.redirect_stdout(sortie):
                code = cli.main(["install", "--target", str(self.racine), "--public-copy", depot,
                                 "--public-copy-paths", ",".join(motifs)])
            self.assertEqual(code, 2, sortie.getvalue())
            self.assertFalse((self.racine / ".socle").exists())
        self.assertIsNone(installeur.refus_de_la_copie(self.racine, DEPOT, ["src/**"]))

    def test_les_deux_options_vont_ensemble(self):
        sortie = io.StringIO()
        with contextlib.redirect_stderr(sortie):
            self.assertEqual(cli.main(["install", "--target", str(self.racine), "--public-copy", DEPOT]), 2)
        self.assertIn("vont ensemble", sortie.getvalue())

    def test_le_balayage_de_mutation_ne_se_planifie_pas(self):
        """Il prendrait des heures de minutes privées ; celui déjà posé part."""
        depots_modeles.installer(self.racine, "python-pytest")
        flux = self.racine / mutation.WORKFLOW
        self.assertTrue(flux.is_file())
        depots_modeles.installer(self.racine, "python-pytest", publique=(DEPOT, ["calc.py"]))
        self.assertFalse(flux.exists())
        projet = config.Projet.charger(self.racine)
        niveau, message, _, _ = mutation.etat_du_balayage(projet, outils.fichiers_courants(self.racine),
                                                          lambda f: outils.lire_a(self.racine, None, f))
        self.assertEqual(niveau, "indisponible")
        self.assertIn("mutation-run --record", message)

    def test_les_deux_workflows_dans_chaque_langue(self):
        """La copie suit la langue de la mémoire, qu'elle n'a plus : son
        workflow la porte."""
        for lg, options in (("fr", ""), ("en", " --language en")):
            with self.subTest(langue=lg):
                shutil.rmtree(self.racine / ".socle", ignore_errors=True)
                shutil.rmtree(self.racine / "memory", ignore_errors=True)
                depots_modeles.installer(self.racine, "rust", langue_memoire=lg, publique=(DEPOT, ["calc.py"]))
                git(self.racine, "add", "-A")
                git(self.racine, "commit", "-qm", lg, "--no-verify", "--allow-empty")
                projet = config.Projet.charger(self.racine)
                self.assertEqual(langue.du_projet(projet), lg)
                texte = copie.workflow(projet, "HEAD")
                self.assertIn(f"public-copy run{options} 2>&1", texte)
                self.assertIn(f"public-copy report{options} --status", texte)
                self.assertNotIn("@@", texte + self.lire(installeur.CI_DU_SOCLE))
                self.assertIn('branches: ["ci/**"]', texte)
                etape = installeur.etapes_de_ci([self.lire(".socle/adapter.toml")]).strip().splitlines()[-1]
                self.assertIn(etape, texte)
                self.assertIn(etape, self.lire(installeur.CI_DU_SOCLE))


if __name__ == "__main__":
    unittest.main()
