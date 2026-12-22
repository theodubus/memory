import os
import unittest

from socle import selftest as autotest, verification


class TestAttribution(unittest.TestCase):
    """L'auto-test ne compte un défaut comme attrapé que par le contrôle
    attendu : le rapport nomme TOUS les contrôles, réussis compris."""

    def cas(self, controle):
        return autotest.Cas("x", "x", "git", controle, None)

    def test_seule_la_synthese_compte(self):
        sortie = "  docs.valeurs    ok\n  memoire.budgets   ECHEC\n\nECHEC — 1 contrôle(s) : memoire.budgets"
        self.assertTrue(autotest._attrape_par(self.cas("memoire.budgets"), sortie))
        self.assertFalse(autotest._attrape_par(self.cas("docs.valeurs"), sortie))

    def test_un_controle_que_le_hook_nomme_aussi_s_attrape_en_ci(self):
        """B-0044, L4 : `memoire.preuves` n'était compté attrapé que par la
        phrase du refus du hook ; le même défaut, commité, passait pour muet."""
        sortie = "  memoire.preuves   ECHEC\n\nECHEC — 1 contrôle(s) : memoire.preuves"
        self.assertTrue(autotest._attrape_par(self.cas("memoire.preuves"), sortie))
        self.assertFalse(autotest._attrape_par(self.cas("memoire.preuves"), "ECHEC — 1 contrôle(s) : docs.valeurs"))

    def test_raison_du_hook_de_l_agent(self):
        self.assertTrue(autotest._attrape_par(self.cas("anti-fabrication"), "SHA fabriqué : abc…"))
        self.assertFalse(autotest._attrape_par(self.cas("anti-fabrication"), "autre raison"))


class TestCouverture(unittest.TestCase):
    """B-0044, L4 : huit contrôles sur trente-trois n'avaient aucun défaut
    injecté, et un garde-fou qu'on n'a jamais vu échouer ne prouve rien."""

    def test_chaque_controle_a_son_defaut_injecte_ou_sa_raison(self):
        from socle import context as contexte

        couverts = {c.controle for c in autotest._cas()}
        self.assertEqual(sorted(set(contexte.charger_controles()) - couverts - set(autotest.SANS_DEFAUT)), [])
        self.assertTrue(all(raison.strip() for raison in autotest.SANS_DEFAUT.values()))

    def test_chaque_refus_reconnu_a_son_defaut_injecte(self):
        couverts = {c.controle for c in autotest._cas()}
        self.assertEqual(sorted(set(autotest.RAISONS_AGENT) - couverts), [])


class TestAtelierPartage(unittest.TestCase):
    """L6 : les cas tournent sur plusieurs fils ; une origine privée se
    prépare une fois, et chaque clone a son propre dossier."""

    def test_l_atelier_coupe_la_maintenance_automatique_de_git(self):
        """La CI de bd1fc51 : un clone parallèle de l'origine a perdu un objet
        que la maintenance automatique de git rangeait en arrière-plan."""
        import subprocess
        from pathlib import Path

        import socle

        a = autotest.Atelier(Path(socle.__file__).resolve().parent.parent, False)
        self.addCleanup(a.nettoyer)
        lire = lambda cle: subprocess.run(["git", "config", "--get", cle], cwd=a.dossier, env=a.env,
                                          capture_output=True, text=True).stdout.strip()
        self.assertEqual([lire("gc.auto"), lire("maintenance.auto"), lire("receive.autogc")], ["0", "false", "false"])

    def test_l_atelier_ne_lit_pas_le_vrai_depot_public(self):
        """L'état d'un projet en ligne interroge le dépôt public du socle
        (ADR-0164) : l'auto-test, que la CI de chaque projet joue, ne dépend
        ni du réseau ni de la version publiée."""
        import subprocess
        from pathlib import Path

        import socle
        from socle import versions

        a = autotest.Atelier(Path(socle.__file__).resolve().parent.parent, False)
        self.addCleanup(a.nettoyer)
        p = subprocess.run(["git", "ls-remote", versions.DEPOT], cwd=a.dossier, env=a.env, capture_output=True, text=True)
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("socle-public-absent", p.stderr)

    def test_un_clone_de_l_origine_passe_par_le_protocole(self):
        """B-0341 : la CI de chess, « hardlink different from source » ; un
        clone local lit le dossier des objets de l'origine, où la quarantaine
        d'un push d'un autre cas change sous lui. La course elle-même ne se
        rend pas déterministe : l'essai ciblé de T-0171 la mesure."""
        from pathlib import Path

        import socle

        a = autotest.Atelier(Path(socle.__file__).resolve().parent.parent, False)
        self.addCleanup(a.nettoyer)
        a.origine = a.dossier / "origine"
        appels = []
        a.git = lambda cwd, *args, env=None: appels.append(args) or ""
        a.clone()
        clones = [x for x in appels if x[0] == "clone"]
        self.assertEqual(len(clones), 1)
        self.assertIn("--no-local", clones[0])
        # Le clone_prive du mode compagnon clone aussi le dépôt privé, où
        # d'autres cas poussent : par le protocole de même.
        appels.clear()
        a.origine_privee = lambda mode: a.dossier / f"origine-{mode}"
        a.clone_prive("compagnon")
        clones = [x for x in appels if "clone" in x]
        self.assertEqual(len(clones), 2)
        self.assertTrue(all("--no-local" in x for x in clones), clones)

    def test_un_clone_qui_echoue_n_echoue_que_son_cas(self):
        """B-0341 : le clone était hors du `try` de `jouer`, et son échec
        faisait tomber l'auto-test entier au lieu d'un cas."""
        class Atelier:
            def __init__(self, panne):
                self.panne = panne

            def clone(self):
                if self.panne:
                    raise RuntimeError("git clone -q : fatal: hardlink different from source")
                return "cas-01"

        temoin = ("témoin", lambda a, c: f"sortie de {c}", None)
        sortie, panne = autotest.jouer(Atelier(True), temoin)
        self.assertIsNone(sortie)
        self.assertIsInstance(panne, RuntimeError)
        self.assertEqual(autotest.jouer(Atelier(False), temoin), ("sortie de cas-01", None))

    def test_une_origine_privee_se_prepare_une_fois_sur_plusieurs_fils(self):
        from concurrent.futures import ThreadPoolExecutor
        from pathlib import Path

        import socle

        a = autotest.Atelier(Path(socle.__file__).resolve().parent.parent, False)
        self.addCleanup(a.nettoyer)
        a.preparer()
        with ThreadPoolExecutor(max_workers=4) as fils:
            origines = list(fils.map(lambda _: a.origine_privee("chiffre"), range(4)))
            clones = list(fils.map(lambda _: a.clone(), range(4)))
        self.assertEqual(len(set(origines)), 1)
        self.assertEqual(len(set(clones)), 4)
        self.assertTrue((origines[0] / "memory/private/canonical.md").is_file())

    def test_une_origine_en_mode_amont_porte_ses_phrases_et_le_test_qui_les_lit(self):
        """T-0275 : l'origine des cas du juge des phrases en mode amont,
        préparée une fois ; son test passe sur le moteur qu'elle porte."""
        import subprocess
        import sys
        from pathlib import Path

        import socle

        a = autotest.Atelier(Path(socle.__file__).resolve().parent.parent, False)
        self.addCleanup(a.nettoyer)
        a.preparer()
        origine = a.origine_amont()
        self.assertEqual(a.origine_amont(), origine)
        c = a.clone_amont()
        self.assertIn('mode = "amont"', (c / ".socle/engine.lock").read_text(encoding="utf-8"))
        agents = (c / ".socle/engine/socle/templates/AGENTS.md").read_text(encoding="utf-8")
        ne_jamais = agents[agents.index("### Ne jamais"):]
        self.assertIn(autotest.PHRASES_AMONT["gardee"], ne_jamais)
        self.assertNotIn(autotest.PHRASES_AMONT["libre"], ne_jamais)
        self.assertIn(autotest.PHRASES_AMONT["format"],
                      (c / ".socle/engine/socle/FORMAT.md").read_text(encoding="utf-8"))
        r = subprocess.run([sys.executable, "-m", "unittest", "-q", "tests.test_textes"], cwd=c,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


class TestEtagesSousLaCiExigee(unittest.TestCase):
    """D-0071 : les étages de l'atelier passent un environnement, où un `gh`
    simulé dit la CI du socle exigée sur la branche par défaut."""

    def test_un_fichier_protege_en_attente_se_commite_et_se_pousse_sous_la_ci_exigee(self):
        from pathlib import Path

        import socle

        a = autotest.Atelier(Path(socle.__file__).resolve().parent.parent, False)
        self.addCleanup(a.nettoyer)
        a.preparer()
        c = a.clone()
        autotest.protege_en_attente(a, c)
        # Sans la CI exigée, le commit attend la réponse de l'humain.
        self.assertIn("protege.fichiers", autotest.etage_git(a, c))
        env = autotest.ci_exigee(a, c)
        self.assertEqual(autotest.etage_git(a, c, env=env), "")
        self.assertEqual(autotest.etage_push(a, c, env=env), "")

    def test_il_se_pousse_aussi_vers_une_branche_deja_poussee(self):
        """Le hook avant push juge la plage qui part comme la CI : sur une
        branche déjà poussée, il refusait le fichier en attente, que D-0071
        laisse pousser (constaté le 8 novembre, sur ce dépôt)."""
        from pathlib import Path

        import socle

        a = autotest.Atelier(Path(socle.__file__).resolve().parent.parent, False)
        self.addCleanup(a.nettoyer)
        a.preparer()
        c = a.clone()
        env = autotest.ci_exigee(a, c)
        autotest.protege_en_attente(a, c)
        # La branche existe déjà en face, sans le fichier protégé : sinon le
        # push en créerait une neuve, sans plage à juger.
        self.assertEqual(autotest.etage_push(a, c, hooks=False, env=env), "")
        self.assertEqual(autotest.etage_git(a, c, env=env), "")
        self.assertEqual(autotest.etage_push(a, c, env=env), "")
        # La CI, elle, le refuse jusqu'à la réponse de l'humain.
        r = a.socle(c, "check", "--stage", "ci", "--base", "origin/main", env=env)
        self.assertNotEqual(r.returncode, 0)
        self.assertRegex(r.stdout, r"ECHEC — .*protege\.fichiers")


AUTOTEST_ENSUITE = bool(os.environ.get(autotest.ENSUITE))
ETAPES_RAPIDES = bool(os.environ.get(verification.RAPIDE))


class TestInjection(unittest.TestCase):
    # `socle ci` lance l'auto-test lui-même, juste après la suite de tests :
    # il ne tourne pas deux fois (L6). Trop long pour une fin de tour, il
    # attend la CI (D-0019).
    @unittest.skipIf(AUTOTEST_ENSUITE, "lancé juste après par la même CI, qui ne le joue pas deux fois")
    @unittest.skipIf(ETAPES_RAPIDES, "trop long pour une fin de tour : la CI le joue à chaque push")
    def test_chaque_defaut_est_attrape_et_chaque_temoin_passe(self):
        rapport = autotest.executer()
        self.assertTrue(rapport.reussi, rapport.texte())
        # Depuis le jalon 7, aucun défaut du cadrage n'est déclaré non couvert.
        self.assertEqual([c.controle for c in rapport.constats if c.gravite == "indisponible"], [])


if __name__ == "__main__":
    unittest.main()
