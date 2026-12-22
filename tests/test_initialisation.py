"""Le jalon 8 : l'installeur qui choisit l'adaptateur, pose la mémoire
privée et montre le diff de politique à la mise à jour ; et les
trois entrées d'initialisation."""

import io
import os
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from contextlib import redirect_stdout
from pathlib import Path

from socle import config, initialization as initialisation, installer as installeur, memory as memoire, messages
from socle.templates import gabarit
from tests import depots_modeles

MOTEUR = Path(__file__).resolve().parent.parent / "engine"


def depot(fichiers: dict[str, str]) -> Path:
    racine = Path(tempfile.mkdtemp(prefix="socle-init-"))
    env = {**os.environ, "HOME": str(racine), "GIT_CONFIG_NOSYSTEM": "1"}
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=racine, check=True, env=env)
    for chemin, texte in fichiers.items():
        p = racine / chemin
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(texte, encoding="utf-8")
    return racine


def installer(racine: Path, adaptateur="python", **options) -> tuple[int, str]:
    flux = io.StringIO()
    with redirect_stdout(flux):
        code = installeur.installer(racine, adaptateur, "@essai", source=MOTEUR, **options)
    return code, flux.getvalue()


class Base(unittest.TestCase):
    racine = None

    def tearDown(self):
        if self.racine:
            shutil.rmtree(self.racine, ignore_errors=True)


class TestAdaptateurDetecte(Base):
    def test_selon_les_fichiers(self):
        self.racine = depot({"Cargo.toml": "[package]\n"})
        self.assertEqual(installeur.detecter_adaptateur(self.racine), "rust")
        (self.racine / "Cargo.toml").unlink()
        (self.racine / "calc.py").write_text("x = 1\n")
        self.assertEqual(installeur.detecter_adaptateur(self.racine), "python")
        (self.racine / "pyproject.toml").write_text("[tool.pytest.ini_options]\n")
        self.assertEqual(installeur.detecter_adaptateur(self.racine), "python-pytest")

    def test_rien_a_detecter_la_question_revient_a_l_humain(self):
        self.racine = depot({})
        self.assertIsNone(installeur.detecter_adaptateur(self.racine))
        flux = io.StringIO()
        with redirect_stdout(flux), __import__("contextlib").redirect_stderr(flux):
            self.assertEqual(installeur.installer(self.racine, "auto", source=MOTEUR), 2)
        self.assertIn("langage non détecté", flux.getvalue())


class TestMemoirePriveeALInstallation(Base):
    def test_compagnon_sans_clone_le_dit(self):
        self.racine = depot({"calc.py": "x = 1\n"})
        code, sortie = installer(self.racine, prive="compagnon", relecture="lots", demandes_privees=True)
        politique = (self.racine / config.FORMAT_ACTUEL.politique).read_text()
        self.assertIn('[private]\nmode = "compagnon"\nreview = "lots"\nrequests = true\n', politique)
        self.assertIn("memory/private/", (self.racine / ".gitignore").read_text())
        self.assertIn("dépôt privé absent", sortie)
        self.assertIn("mettre en place le dépôt privé", sortie.split("Et maintenant :")[1])
        etapes = sortie.split("Et maintenant :")[1]
        self.assertIn("mettre en place le dépôt privé", etapes)
        # Son verrou manque, mais ni une correction ni l'adoption n'y peuvent rien.
        self.assertNotIn("--adoption", etapes)
        # La revue de B-0150 : seul l'humain peut agir, l'installation a réussi.
        self.assertEqual(code, 0, sortie)
        self.assertIn("sa mise en place revient à l'humain", sortie)

    def test_chiffre_pose_le_filtre(self):
        self.racine = depot({"calc.py": "x = 1\n"})
        code, sortie = installer(self.racine, prive="chiffre", filtre="git-crypt")
        self.assertIn("memory/private/** filter=git-crypt", (self.racine / ".gitattributes").read_text())
        self.assertIn("filtre « git-crypt » non configuré", sortie)

    def test_la_politique_du_gabarit_reecrite(self):
        texte = installeur.politique_privee(gabarit("policy.toml"), "chiffre", None, False)
        self.assertIn('[private]\nmode = "chiffre"\nrequests = false\n', texte)
        self.assertNotIn("# [private]", texte)


class TestInstallationVerte(Base):
    def test_le_code_existant_entre_a_mesurer_et_l_installation_finit_verte(self):
        """B-0034, P1 : sur un projet qui a déjà du code, l'installation
        finissait en échec, faute de plafond de mutation."""
        self.racine = depot({"pyproject.toml": "[tool.pytest.ini_options]\n", "src/calc.py": "def f():\n    return 1\n"})
        code, sortie = installer(self.racine, "python-pytest")
        self.assertEqual(code, 0, sortie)
        self.assertIn('"src/calc.py" = { pending = true }',
                      (self.racine / config.FORMAT_ACTUEL.garde_fous).read_text())

    def test_l_installation_dit_les_outils_que_la_ci_installe(self):
        """B-0090 : la CI installe pytest, mais rien ne disait que
        l'environnement de l'agent en a besoin aussi ; le pilote l'a appris
        par un `verify` rouge."""
        self.racine = depot({"README.md": "# neuf\n"})
        code, sortie = installer(self.racine, "python-pytest")
        self.assertEqual(code, 0, sortie)
        etapes = sortie.split("Et maintenant :")[1]
        self.assertIn("donner à l'agent les outils que la CI installe : `python3 -m pip install pytest mutmut`, "
                      "là où il travaille ; en session cloud, dans le script d'installation de l'environnement",
                      etapes)
        # Un adaptateur sans outil à installer n'en dit rien.
        autre = depot({"calc.py": "x = 1\n"})
        self.addCleanup(shutil.rmtree, autre, ignore_errors=True)
        code, sortie = installer(autre, "python")
        self.assertEqual(code, 0, sortie)
        self.assertNotIn("outils que la CI installe", sortie)

    def test_la_protection_de_la_branche_n_exige_que_la_ci(self):
        """B-0093 : la revue des propriétaires du code, exigée, aurait bloqué
        toute fusion du pilote : son agent ouvre les pull requests au nom de
        l'humain, qui ne peut pas approuver les siennes."""
        self.racine = depot({"calc.py": "x = 1\n"})
        code, sortie = installer(self.racine)
        protection = next(e for e in installeur.et_maintenant(self.racine, False, [])
                          if "protéger la branche par défaut" in e)
        self.assertIn("un ensemble de règles qui y exige la CI « Socle — verify, contrôles, auto-test » (", protection)
        self.assertIn("La revue des propriétaires du code ne s'y ajoute que si un autre humain relit", protection)

    def test_l_installation_dit_quoi_faire_ensuite(self):
        """B-0034, P2 : l'audit ne montre que ce qui échoue ou avertit, puis
        les étapes de l'humain, dans l'ordre, chacune avec sa commande."""
        self.racine = depot({"calc.py": "x = 1\n"})
        code, sortie = installer(self.racine)
        self.assertRegex(sortie, r"… et \d+ autre\(s\) contrôle\(s\) sans rien à signaler")
        etapes = sortie.split("Et maintenant :")[1].strip().splitlines()
        self.assertIn("socle init --brief", etapes[0])
        self.assertIn("git commit", etapes[1])
        self.assertIn("ouvrir l'agent", etapes[2])

    def test_des_plafonds_deja_mesures_sont_repris(self):
        """B-0009, relevé par l'essai à blanc sur chess : les plafonds qu'un
        projet avait mesurés se perdaient à l'adoption, chaque module « à
        mesurer » jusqu'à un balayage de plusieurs heures."""
        self.racine = depot({"pyproject.toml": "[tool.pytest.ini_options]\n",
                             "src/calc.py": "def f():\n    return 1\n", "src/autre.py": "def g():\n    return 2\n"})
        dossier = Path(tempfile.mkdtemp(prefix="socle-plafonds-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        caps = dossier / "plafonds.toml"
        caps.write_text('[mutation.caps]\n"src/calc.py" = { max = 3, reason = "mesuré par le projet" }\n'
                        '"src/autre.py" = { max = 0 }\n"src/absent.py" = { max = 1 }\n')
        self.assertEqual(installeur.lire_plafonds(caps)["src/calc.py"], {"max": 3, "reason": "mesuré par le projet"})
        code, sortie = installer(self.racine, "python-pytest", adoption=True, plafonds=caps)
        self.assertEqual(code, 0, sortie)
        gf = (self.racine / config.FORMAT_ACTUEL.garde_fous).read_text()
        self.assertIn('"src/calc.py" = { max = 3, reason = "mesuré par le projet" }', gf)
        self.assertIn('"src/autre.py" = { max = 0, reason = "repris de plafonds.toml à l\'installation" }', gf)
        self.assertIn("plafonds de mutation repris de plafonds.toml : 2", sortie)
        self.assertIn("écartés, faute d'un module de ce nom qui porte du code : src/absent.py", sortie)

    def test_des_plafonds_illisibles_arretent_l_installation_avant_d_ecrire(self):
        self.racine = depot({"src/calc.py": "def f():\n    return 1\n"})
        dossier = Path(tempfile.mkdtemp(prefix="socle-plafonds-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        caps = dossier / "plafonds.toml"
        for texte, faute in (("[mutation.caps]\n\"src/calc.py\" = { max = -1 }\n", "entier positif ou nul"),
                             ("[autre]\n", "aucune table"), ("= faux", "illisible")):
            caps.write_text(texte)
            with self.assertRaises(ValueError) as e:
                installeur.lire_plafonds(caps)
            self.assertIn(faute, str(e.exception))
        import contextlib
        with contextlib.redirect_stderr(io.StringIO()) as erreurs:
            code, _ = installer(self.racine, "python-pytest", plafonds=caps)
        self.assertEqual(code, 2)
        self.assertIn("illisible", erreurs.getvalue())
        self.assertFalse((self.racine / ".socle").exists())

    def test_garde_fous_initiaux_sans_mutation(self):
        texte = installeur.garde_fous_initiaux(depot({"calc.py": "def f():\n    return 1\n"}),
                                               (MOTEUR / "socle/adapters/python.toml").read_text())
        self.assertNotIn("pending = true }", texte)


class TestMiseAJour(Base):
    def setUp(self):
        self.racine = depot({"calc.py": "x = 1\n"})
        depots_modeles.installer(self.racine)

    def test_le_verrou_note_le_format(self):
        self.assertIn(f"format = {config.FORMAT}", (self.racine / config.FORMAT_ACTUEL.lock).read_text())

    def test_la_politique_changee_est_montree_jamais_ecrasee(self):
        p = self.racine / config.FORMAT_ACTUEL.politique
        p.write_text(p.read_text().replace("max_attempts = 3", "max_attempts = 5"))
        self.assertTrue(installeur.diff_politique(self.racine))
        code, sortie = installer(self.racine)
        self.assertIn("mise à jour : moteur", sortie)
        self.assertIn("+max_attempts = 3", sortie)
        self.assertIn("max_attempts = 5", p.read_text())

    def test_la_memoire_privee_s_ajoute_a_un_projet_installe(self):
        """P4 du relevé du parcours (B-0034) : l'option annonçait la mémoire
        privée sans écrire la politique, qui la laissait non configurée."""
        code, sortie = installer(self.racine, prive="compagnon", relecture="lots")
        politique = (self.racine / config.FORMAT_ACTUEL.politique).read_text()
        self.assertIn('[private]\nmode = "compagnon"\nreview = "lots"\nrequests = false\n', politique)
        self.assertIn("mémoire privée ajoutée à la politique", sortie)
        self.assertEqual(config.Projet.charger(self.racine).pol("private", "mode"), "compagnon")

    def test_une_memoire_privee_deja_choisie_n_est_pas_reecrite(self):
        depots_modeles.installer(self.racine, prive="chiffre")
        depots_modeles.installer(self.racine, prive="compagnon")
        self.assertEqual(config.Projet.charger(self.racine).pol("private", "mode"), "chiffre")

    def test_une_mise_a_jour_propose_d_abord_l_approbation(self):
        etapes = installeur.et_maintenant(self.racine, True, ["protege.fichiers", "docs.liens"])
        self.assertIn("socle approve --text", etapes[0])
        self.assertIn("1 contrôle(s) en échec ci-dessus (docs.liens)", etapes[1])
        self.assertIn('git commit -m "Mettre à jour le socle', etapes[2])
        self.assertFalse(any("socle init" in e for e in etapes))

    def test_en_session_cloud_une_mise_a_jour_approuve_dans_une_session_neuve(self):
        """B-0107 : la session du pilote qui mettait le socle à jour attendait
        la validation de Théo ; à deux dépôts, elle a redémarré sans ses
        hooks. Sans terminal, l'approbation passe par une demande, posée dans
        une session neuve sur le seul dépôt du projet."""
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": "true"}):
            etapes = installeur.et_maintenant(self.racine, True, ["protege.fichiers"])
        self.assertNotIn("socle approve --text", etapes[0])
        self.assertIn("sans rien attendre", etapes[0])
        self.assertIn("session neuve sur le seul dépôt du projet", etapes[0])
        # B-0149 : le pilote a appris le contrat de sa demande au refus du
        # lint, et sa liste de 54 fichiers en dépassait le budget.
        self.assertIn('La poser par `python3 .socle/socle new request "<décision>"`, qui en dit le contrat', etapes[0])
        self.assertIn("ces lignes ne comptent pas dans le budget de la demande", etapes[0])
        # La relecture de B-0149 : poussée seule, la demande est jugée par le
        # moteur d'avant, qui compte encore ces lignes ; rien ne le disait.
        self.assertIn("Poussée seule d'abord, la demande est jugée par la CI avec le moteur d'avant, qui peut "
                      "encore compter ces lignes dans son budget et la refuser : ce refus cesse une fois les "
                      "fichiers protégés commités", etapes[0])
        # B-0148 : deux refus du hook avant commit sur le pilote ; l'ordre
        # des commits se dit.
        commit = next(e for e in etapes if "git commit" in e)
        self.assertIn("dans la session qui pose la demande, commiter en deux temps : d'abord la demande seule", commit)
        self.assertIn("Le hook avant commit refuse une référence, chemin ou identifiant", commit)
        self.assertIn("avec ce qui les cite (journal, chantier actif)", commit)
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": ""}):
            hors_cloud = installeur.et_maintenant(self.racine, True, ["protege.fichiers"])
        self.assertTrue(next(e for e in hors_cloud if "git commit" in e).startswith("commiter puis pousser"))

    def test_la_session_qui_a_ajoute_le_depot_du_socle_ne_commite_rien_de_protege_avant_la_demande(self):
        """B-0152 : « Et maintenant » disait à la session qui a dû ajouter le
        dépôt du socle d'y commiter, la demande posée ensuite dans une
        session neuve ; le hook avant commit refuse un fichier protégé
        changé qu'aucune demande en attente ne couvre."""
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": "true"}):
            etapes = installeur.et_maintenant(self.racine, True, ["protege.fichiers"])
        session = etapes[0].split("Une session qui a dû ajouter le dépôt du socle", 1)[1]
        self.assertNotIn("y commiter", session)
        self.assertIn("n'y commite les fichiers protégés qu'après la demande", session)
        self.assertLess(session.index("y poser la demande"), session.index("commiter en deux temps"))
        # Sans la CI du socle exigée, la demande ne laisse rien commiter
        # avant la réponse, que cette session ne peut attendre.
        self.assertIn("sinon, n'y rien commiter, et refaire la mise à jour dans une session neuve sur le seul "
                      "dépôt du projet", session)
        with unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": "true"}), messages.dans("en"):
            anglais = installeur.et_maintenant(self.racine, True, ["protege.fichiers"])[0]
        self.assertIn("commits the protected files there only after the request", anglais)

    def test_l_approbation_en_session_cloud_nomme_protected_et_dit_un_cas_par_sous_point(self):
        """B-0434 : l'étape tenait en un paragraphe d'environ 1 500
        caractères qui mêlait la branche qui exige la CI du socle, celle qui
        ne l'exige pas et la session qui a dû ajouter le dépôt du socle ; et
        les lignes de la demande se recopiaient à la main."""
        for lg, attendus in (("fr", ("la branche par défaut exige la CI du socle :", "elle ne l'exige pas :",
                                     "Une session qui a dû ajouter le dépôt du socle")),
                             ("en", ("the default branch requires the socle CI:", "it does not require it:",
                                     "A session that had to add the socle's repository"))):
            with unittest.mock.patch.dict(os.environ, {"CLAUDE_CODE_REMOTE": "true"}), messages.dans(lg):
                etape = installeur.et_maintenant(self.racine, True, ["protege.fichiers"])[0]
            tete, *sous_points = etape.split("\n     - ")
            self.assertIn("--protected", tete)
            self.assertNotIn("socle check` les donne", tete)
            self.assertEqual(len(sous_points), 3)
            for point, debut in zip(sous_points, attendus):
                self.assertTrue(point.startswith(debut), point)
                self.assertNotIn("\n", point)

    def test_le_code_de_sortie_distingue_l_attente_de_l_humain_d_un_echec(self):
        """B-0150 : sur le pilote, l'installeur rendait 1 pour une mise à
        jour réussie qui attendait l'approbation de ses fichiers protégés."""
        attentes = installeur.attentes_de_l_humain(self.racine)
        self.assertEqual(attentes, {"protege.fichiers"})
        self.assertEqual(installeur.code_de_sortie(1, ["protege.fichiers"], attentes), 0)
        self.assertEqual(installeur.code_de_sortie(1, ["protege.fichiers", "docs.liens"], attentes), 1)
        self.assertEqual(installeur.code_de_sortie(1, [], attentes), 1)
        self.assertEqual(installeur.code_de_sortie(0, [], attentes), 0)

    def test_une_installation_dit_de_proteger_la_branche(self):
        """B-0044, L2 (R1) : rien ne disait à l'humain d'exiger la CI avant
        de fusionner, sans quoi une CI rouge n'empêche rien."""
        etapes = installeur.et_maintenant(self.racine, False, [])
        protection = next(e for e in etapes if "protéger la branche par défaut" in e)
        self.assertIn("« Socle — verify, contrôles, auto-test »", protection)
        self.assertLess(etapes.index(protection), len(etapes) - 1)
        self.assertFalse(any("protéger la branche" in e for e in installeur.et_maintenant(self.racine, True, [])))


class TestEntrees(Base):
    def charger(self):
        return config.Projet.charger(self.racine)

    def test_rien(self):
        self.racine = depot({})
        depots_modeles.installer(self.racine)
        with redirect_stdout(io.StringIO()) as flux:
            self.assertEqual(initialisation.initialiser(self.charger()), 0)
        questions = initialisation.questions_de_depart(self.charger(), None, False)
        self.assertEqual(len(questions), 6)
        self.assertTrue(all(q.defaut and q.effet for q in questions))
        d = next((self.racine / "memory/requests").glob("D-0001-*.md")).read_text()
        self.assertIn("Défaut : aucun", d)
        self.assertIn("Ce qui revient maintenant à l'agent", flux.getvalue())
        humain = flux.getvalue().split("Pour toi :")[1].split("Ce qui revient")[0]
        self.assertIn("la demande D-0001 doit être sur GitHub", humain)
        self.assertEqual(len(initialisation.pour_toi("D-0042")), 3)

    def test_les_questions_de_depart_posent_la_livraison(self):
        """D-0058 : par défaut une branche de développement et une seule pull
        request ouverte ; une par sujet, seulement au choix de l'humain."""
        self.racine = depot({})
        depots_modeles.installer(self.racine)
        questions = initialisation.questions_de_depart(self.charger(), None, False)
        livraison = [q for q in questions if "pull request" in q.texte]
        self.assertEqual(len(livraison), 1)
        self.assertTrue(livraison[0].defaut.startswith("une branche de développement"))
        self.assertIn("par tâche", livraison[0].texte)

    def test_cadrage_archive_tel_quel(self):
        self.racine = depot({})
        depots_modeles.installer(self.racine)
        doc = self.racine.parent / f"{self.racine.name}-cadrage.md"
        doc.write_text("# Cadrage\n\n## Objectif\n\nUn but.\n")
        try:
            archive, emp = initialisation.archiver_cadrage(self.racine, doc)
            self.assertEqual((self.racine / archive).read_bytes(), doc.read_bytes())
            self.assertTrue(emp.startswith("sha256:"))
            with redirect_stdout(io.StringIO()):
                initialisation.initialiser(self.charger(), cadrage=doc)
        finally:
            doc.unlink()
        journal = next((self.racine / "memory/journal").glob("*.md")).read_text()
        self.assertIn("Document de cadrage archivé tel quel", journal)
        demande = next((self.racine / "memory/requests").glob("D-*.md")).read_text()
        self.assertIn("celui du document de cadrage", demande)

    def test_avec_une_memoire_privee_le_cadrage_s_archive_en_prive(self):
        """B-0044, L3 : le cadrage, d'où viennent les termes privés, était
        archivé en public même avec une mémoire privée."""
        self.racine = depot({})
        depots_modeles.installer(self.racine, prive="chiffre")
        dossier = Path(tempfile.mkdtemp(prefix="socle-cadrages-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        doc = dossier / "cadrage.md"
        doc.write_text("# Cadrage\n\nLe projet Mistral.\n")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(initialisation.initialiser(self.charger(), cadrage=doc), 0)
        self.assertEqual((self.racine / "memory/private/archives/cadrage.md").read_text(), doc.read_text())
        self.assertFalse((self.racine / "memory/archives/cadrage.md").exists())
        journal = next((self.racine / "memory/private/journal").glob("*.md")).read_text()
        self.assertIn("zone=privee", journal)
        self.assertIn(f"## {'P'}J-", journal)

    def test_un_second_cadrage_n_ecrase_pas_le_premier(self):
        """B-0044, L1 : l'archive « telle quelle » était écrasée par un second
        document du même nom, et un nom avec une espace cassait sa référence."""
        self.racine = depot({})
        depots_modeles.installer(self.racine)
        dossier = Path(tempfile.mkdtemp(prefix="socle-cadrages-"))
        self.addCleanup(shutil.rmtree, dossier, ignore_errors=True)
        doc = dossier / "mon cadrage.md"
        doc.write_text("# Premier\n")
        premiere, emp1 = initialisation.archiver_cadrage(self.racine, doc)
        self.assertNotIn(" ", premiere)
        self.assertEqual(initialisation.archiver_cadrage(self.racine, doc), (premiere, emp1))
        doc.write_text("# Second\n")
        seconde, emp2 = initialisation.archiver_cadrage(self.racine, doc)
        self.assertNotEqual(seconde, premiere)
        self.assertEqual((self.racine / premiere).read_text(), "# Premier\n")
        self.assertEqual((self.racine / seconde).read_text(), "# Second\n")

    def test_la_demande_de_depart_renvoie_au_fichier_d_instructions_qui_existe(self):
        """Quand l'installeur garde CLAUDE.md, lu par le projet, le lien vers
        AGENTS.md était mort."""
        self.racine = depot({"CLAUDE.md": "# Projet\n", "tests/test_doc.py": "open('CLAUDE.md').read()\n"})
        depots_modeles.installer(self.racine)
        projet = self.charger()
        texte = initialisation.demande_de_depart(projet, "D-0009", initialisation.questions_de_depart(projet, None, False),
                                                 None, "rien du tout")
        self.assertIn("[CLAUDE.md](../../CLAUDE.md)", texte)

    def test_depot_seulement_du_verifiable(self):
        self.racine = depot({"pyproject.toml": "[project]\n", "README.md": "# Projet\n",
                             ".github/workflows/ci.yml": "name: CI\n",
                             "tests/test_calc.py": "def test_un():\n    assert 1 == 1 + 0\n"})
        depots_modeles.installer(self.racine, "python-pytest")
        faits = initialisation.auditer_depot(self.charger())
        self.assertEqual([f.preuve for f in faits],
                         ["pyproject.toml", "tests/test_calc.py", ".github/workflows/ci.yml", "README.md"])
        with redirect_stdout(io.StringIO()):
            initialisation.initialiser(self.charger(), depot=True)
        mem = memoire.Memoire.charger(self.racine)
        self.assertTrue(all(e.statut == "mesure" and e.refs("preuve") for e in mem.entrees("F")))
        self.assertFalse(initialisation.detecter(self.charger()) is None)

    def test_les_workflows_tiennent_en_un_fait_qui_distingue_les_ci(self):
        """B-0170 : sur chess, onze workflows donnaient onze faits « une CI
        GitHub existe », dont sept lancés à la main ou planifiés."""
        self.racine = depot({"README.md": "# Projet\n",
                             ".github/workflows/ci.yml": "name: CI\non: [push, pull_request]\njobs: {}\n",
                             ".github/workflows/ui.yml": "on:\n  pull_request:\n    paths: [ui/**]\n"
                                                         "  workflow_dispatch:\njobs: {}\n",
                             ".github/workflows/mesure.yml": "on: workflow_dispatch\njobs: {}\n",
                             ".github/workflows/nuit.yml": "'on':\n  schedule:\n    - cron: '0 3 * * *'\n",
                             ".github/workflows/bizarre.yml": "name: sans déclencheur\n"})
        depots_modeles.installer(self.racine)
        faits = initialisation.auditer_depot(self.charger())
        workflows = [f for f in faits if f.preuve.startswith(".github/")]
        self.assertEqual(len(workflows), 1)
        self.assertEqual(workflows[0].titre,
                         "Workflows GitHub du projet, qui jugent un push de branche ou une pull request : 2 "
                         "(`ci.yml`, `ui.yml`) ; autres (à la main, planifiés, autre événement) : 2 (`mesure.yml`, "
                         "`nuit.yml`) ; non lus : 1 (`bizarre.yml`)")
        self.assertEqual(workflows[0].preuve, ".github/workflows/bizarre.yml")

    def test_declencheurs_lus_sans_yaml_et_jamais_devines(self):
        lire = initialisation.declencheurs
        self.assertEqual(lire("on: push\n"), {"push"})
        self.assertEqual(lire('"on": [ push , pull_request ]  # commentaire\n'), {"push", "pull_request"})
        self.assertEqual(lire("on: {push: {branches: [main]}}\n"), {"push"})
        self.assertEqual(lire("on:\n  - push\n  - workflow_dispatch\njobs:\n  on: x\n"),
                         {"push", "workflow_dispatch"})
        self.assertEqual(lire("on:\n  push:\n    branches:\n      - main\n\n  # note\n  schedule:\n"
                              "    - cron: '0 0 * * *'\njobs: {}\n"), {"push", "schedule"})
        self.assertIsNone(lire("name: rien\n"))
        self.assertIsNone(lire("on: [push,\n  pull_request]\n"))
        self.assertIsNone(lire("on: ${{ x }}\n"))

    def test_declencheurs_un_push_de_tags_seuls_ne_juge_pas(self):
        """Revue de B-0170, constat 1 : un release.yml sur tags ne juge ni
        une branche ni une pull request."""
        lire = initialisation.declencheurs
        self.assertEqual(lire("on:\n  push:\n    tags: ['v*']\n"), {"push_tags"})
        self.assertEqual(lire("on:\n  push:\n    tags-ignore:\n      - x\n  workflow_dispatch:\n"),
                         {"push_tags", "workflow_dispatch"})
        self.assertEqual(lire("on:\n  push:\n    branches: [main]\n    tags: ['v*']\n"), {"push"})
        self.assertEqual(lire("on:\n  push:\n    tags: ['v*']\n  pull_request:\n"), {"push_tags", "pull_request"})
        self.assertIsNone(lire("on: {push: {tags: ['v*']}}\n"))
        self.assertIsNone(lire("on:\n  push: {tags: ['v*']}\n"))
        self.assertEqual(initialisation.resumer_workflows(
            {"release.yml": lire("on:\n  push:\n    tags: ['v*']\n"),
             "pr.yml": lire("on:\n  push:\n    tags: ['v*']\n  pull_request:\n")}),
            "Workflows GitHub du projet, qui jugent un push de branche ou une pull request : 1 (`pr.yml`) ; "
            "autres (à la main, planifiés, autre événement) : 1 (`release.yml`)")

    def test_declencheurs_formes_compactes_bom_et_non_lus_choisis(self):
        """Revue de B-0170, constats 2 et 3."""
        lire = initialisation.declencheurs
        self.assertEqual(lire("on:\n  schedule:\n  - cron: '0 0 * * *'\n  workflow_dispatch:\n"),
                         {"schedule", "workflow_dispatch"})
        self.assertEqual(lire("on:\n- push\n- pull_request\njobs: {}\n"), {"push", "pull_request"})
        self.assertEqual(lire("﻿on: push\n"), {"push"})
        # Choix écrit : ces formes valides restent « non lues ».
        self.assertIsNone(lire("on: {push: {branches: [main, dev]}, pull_request: {}}\n"))
        self.assertIsNone(lire("on: &t\n  push:\n"))

    def test_resumer_workflows_en_anglais_suit_sa_ponctuation(self):
        """Revue de B-0170, constat 4."""
        from socle import messages
        with messages.dans("en"):
            texte = initialisation.resumer_workflows({"a.yml": {"push"}, "b.yml": {"schedule"}, "c.yml": None})
        self.assertEqual(texte, "The project's GitHub workflows, judging a branch push or a pull request: 1 (`a.yml`); "
                                "others (manual, scheduled, other event): 1 (`b.yml`); unread: 1 (`c.yml`)")

    def test_resumer_workflows_sans_ci(self):
        self.assertEqual(initialisation.resumer_workflows({"a.yml": {"schedule"}}),
                         "Workflows GitHub du projet, qui jugent un push de branche ou une pull request : aucun ; "
                         "autres (à la main, planifiés, autre événement) : 1 (`a.yml`)")


class TestCommandes(Base):
    def test_install_puis_init_par_la_ligne_de_commande(self):
        import argparse

        from socle import cli, requests as demandes

        self.racine = depot({"calc.py": "x = 1\n"})
        ns = argparse.Namespace(target=str(self.racine), adapter="auto", owner="@essai", adoption=False,
                                mode=config.MODE_PROJET, private=None, review=None, private_requests=False,
                                filter="git-crypt")
        with redirect_stdout(io.StringIO()):
            self.assertEqual(cli.cmd_install(ns), 0)
            self.assertEqual(cli.cmd_init(argparse.Namespace(root=str(self.racine), cadrage=None, depot=True)), 0)
        projet = config.Projet.charger(self.racine)
        texte = initialisation.demande_de_depart(projet, "D-0009", initialisation.questions_de_depart(projet, None, True),
                                                 None, "un dépôt existant")
        d = demandes.charger(self.racine, None, "memory/requests/D-0009-questions-de-depart.md", texte)
        self.assertEqual(demandes.linter(d, projet), [])
        # D-0054 : les réponses de base, comme dans toute demande.
        self.assertEqual(d.reponses_possibles(), ["valider", "reponses", "refuser", "contexte-insuffisant"])
