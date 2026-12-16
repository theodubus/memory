"""`socle approve`, la commande de l'humain qui valide son propre changement
protégé : la demande qu'elle écrit passe les contrôles de la mémoire, même
quand sa raison cite une entrée, et dans un dépôt amont comme dans un projet.
Le cas d'origine : Théo l'a lancée dans ce dépôt, sa raison citait un sujet
du backlog, et le hook avant commit a refusé la demande écrite."""

import argparse
import contextlib
import io
import os
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
from pathlib import Path

from socle import (cli, config, context as contexte, checks_memory as controles_memoire, installer as installeur,
                   memory as memoire)
from socle.report import Rapport

MOTEUR = Path(__file__).resolve().parent.parent / "engine"


def git(cwd, *args):
    # Sans `CLAUDECODE` : un commit de ces tests est celui d'un humain, même
    # lancé depuis une session d'agent, dont le hook git le marquerait.
    env = {**{k: v for k, v in os.environ.items() if k != "CLAUDECODE"}, "GIT_AUTHOR_NAME": "t",
           "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t",
           "GIT_CONFIG_NOSYSTEM": "1", "HOME": str(cwd)}
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout


class TestApprobation(unittest.TestCase):
    def setUp(self):
        # Ces tests jouent l'humain : hors de toute session d'agent.
        self.enterContext(unittest.mock.patch.dict(os.environ))
        os.environ.pop("CLAUDECODE", None)
        self.racine = Path(tempfile.mkdtemp(prefix="socle-approbation-"))
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "calc.py").write_text("x = 1\n")
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "python", "@essai", source=MOTEUR)
        (self.racine / "memory/backlog/B-0001-accepter-le-workflow.md").write_text(
            "<!-- socle: couche=backlog zone=publique -->\n# B-0001 — Accepter le workflow\n\n"
            "> statut : ouvert · origine : fichier:calc.py · pour : humain\n")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "installation", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        workflow = self.racine / ".github/workflows/socle.yml"
        workflow.write_text(workflow.read_text() + "# une étape de plus\n")

    def tearDown(self):
        shutil.rmtree(self.racine, ignore_errors=True)

    def approuver(self, *fichiers, texte="Accepté (B-0001)") -> tuple[int, str]:
        erreurs = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(erreurs):
            code = cli.cmd_approve(argparse.Namespace(root=str(self.racine), files=list(fichiers), keys=None, text=texte))
        return code, erreurs.getvalue()

    def test_sans_liste_les_fichiers_changes_se_trouvent_seuls(self):
        """B-0034, P3 : une mise à jour faisait recopier à l'humain chaque
        fichier protégé changé dans `--files`."""
        self.assertEqual(cli.fichiers_a_approuver(config.Projet.charger(self.racine)), [".github/workflows/socle.yml"])
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(io.StringIO()):
            code = cli.cmd_approve(argparse.Namespace(root=str(self.racine), files=None, keys=None,
                                                      text="Mise à jour du socle", oui=True))
        self.assertEqual(code, 0)
        self.assertIn("  - .github/workflows/socle.yml", sortie.getvalue())
        self.assertEqual(cli.fichiers_a_approuver(config.Projet.charger(self.racine)), [])
        demande = next((self.racine / "memory/requests").glob("D-*-approbation-humaine.md")).read_text()
        self.assertIn("`.github/workflows/socle.yml`", demande)

    def test_l_approbation_couvre_le_fichier_protege_change(self):
        from socle import checks_ratchet as controles_cliquet, requests as demandes

        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=self.base)
        r = Rapport()
        controles_cliquet.proteges(ctx, r)
        self.assertTrue(r.erreurs("protege.fichiers"))
        self.assertEqual(demandes.validations_ajoutees(self.racine, self.base, None), [])
        self.assertEqual(self.approuver(".github/workflows/socle.yml")[0], 0)
        self.assertEqual(len(demandes.validations_ajoutees(self.racine, self.base, None)), 1)
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=self.base)
        r = Rapport()
        controles_cliquet.proteges(ctx, r)
        self.assertEqual([c.message for c in r.erreurs("protege.fichiers")], [])

    def test_une_mise_a_jour_attend_sa_demande_poussee_a_la_fin_du_tour(self):
        """B-0115 : en session cloud, l'humain valide la mise à jour dans la
        conversation, et le hook de fin de tour refusait de conclure tant que
        les fichiers protégés changés attendaient sa réponse. Une demande
        poussée qui cite le fichier et son empreinte laisse finir le tour ; le
        commit et la CI attendent toujours la réponse."""
        from socle import checks_ratchet as controles_cliquet, fingerprint as empreinte

        origine = self.racine.parent / (self.racine.name + "-origine.git")
        git(self.racine.parent, "init", "-q", "--bare", str(origine))
        self.addCleanup(shutil.rmtree, origine, ignore_errors=True)
        git(self.racine, "remote", "add", "origin", str(origine))
        pol = self.racine / ".socle/policy.toml"
        pol.write_text(pol.read_text().replace("[human]\n", '[human]\nrepo_url = "https://github.com/x/y"\n', 1))
        git(self.racine, "add", ".socle/policy.toml")
        git(self.racine, "commit", "-qm", "adresse du dépôt", "--no-verify")
        base = git(self.racine, "rev-parse", "HEAD").strip()
        cite = empreinte.courte(empreinte.fichier(self.racine / ".github/workflows/socle.yml"))
        demande = "memory/requests/D-0001-mise-a-jour.md"
        (self.racine / demande).write_text(
            "<!-- socle: couche=demandes zone=publique -->\n# D-0001 — La mise à jour du socle\n\n"
            f"> date : 2026-10-31\n\n## Décision demandée\n\nValider `.github/workflows/socle.yml` et `{cite}`.\n")
        git(self.racine, "add", demande)
        git(self.racine, "commit", "-qm", "la demande", "--no-verify")

        def juger(etage, tete=None) -> Rapport:
            ctx = contexte.Contexte(config.Projet.charger(self.racine), etage=etage, base=base, tete=tete)
            r = Rapport()
            controles_cliquet.proteges(ctx, r)
            return r

        # Pas encore poussée : l'humain ne peut pas la lire. Le hook avant push
        # juge ce qui part, sans le fichier changé dans l'arbre.
        self.assertTrue(juger("agent").erreurs("protege.fichiers"))
        from socle import hooks

        tete = git(self.racine, "rev-parse", "HEAD").strip()
        with unittest.mock.patch("sys.stdin", io.StringIO(f"refs/heads/main {tete} refs/heads/main {'0' * 40}\n")), \
                contextlib.redirect_stderr(io.StringIO()) as flux:
            hooks.git_pre_push(config.Projet.charger(self.racine))
        self.assertNotIn("protege.fichiers", flux.getvalue())
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "main")
        r = juger("agent")
        self.assertEqual([c.message for c in r.erreurs("protege.fichiers")], [])
        self.assertIn("en attente de D-0001", r.texte())
        git(self.racine, "commit", "-qam", "la mise à jour", "--no-verify")
        self.assertTrue(juger("ci", git(self.racine, "rev-parse", "HEAD").strip()).erreurs("protege.fichiers"))

    def test_les_fichiers_en_attente_d_une_demande_se_disent_en_une_ligne(self):
        """B-0455 (T-0304) : pendant l'attente d'une mise à jour, chaque
        commit et chaque push imprimaient une ligne par fichier en attente,
        une quarantaine, sous lesquelles l'agent cherchait le vrai refus. Ils
        se disent en une ligne, leur nombre et la demande ; l'autre faute
        reste dite."""
        from socle import checks_ratchet as controles_cliquet, fingerprint as empreinte

        origine = self.racine.parent / (self.racine.name + "-origine.git")
        git(self.racine.parent, "init", "-q", "--bare", str(origine))
        self.addCleanup(shutil.rmtree, origine, ignore_errors=True)
        git(self.racine, "remote", "add", "origin", str(origine))
        git(self.racine, "checkout", "-q", "--", ".github/workflows/socle.yml")
        pol = self.racine / ".socle/policy.toml"
        pol.write_text(pol.read_text().replace("[human]\n", '[human]\nrepo_url = "https://github.com/x/y"\n', 1))
        git(self.racine, "add", ".socle/policy.toml")
        git(self.racine, "commit", "-qm", "adresse du dépôt", "--no-verify")
        base = git(self.racine, "rev-parse", "HEAD").strip()
        fichiers = sorted(str(f.relative_to(self.racine)) for f in (self.racine / ".socle/engine/socle").glob("*.py"))
        fichiers = fichiers[:40]
        self.assertEqual(len(fichiers), 40)
        lignes = []
        for rel in fichiers:
            f = self.racine / rel
            f.write_text(f.read_text() + "# la mise à jour\n")
            lignes.append(f"- `{rel}` `{empreinte.courte(empreinte.fichier(f))}`")
        demande = "memory/requests/D-0001-mise-a-jour.md"
        (self.racine / demande).write_text(
            "<!-- socle: couche=demandes zone=publique -->\n# D-0001 — La mise à jour du socle\n\n"
            "> date : 2026-12-16\n\n## Décision demandée\n\nValider :\n\n" + "\n".join(lignes) + "\n")
        git(self.racine, "add", demande)
        git(self.racine, "commit", "-qm", "la demande", "--no-verify")
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "main")
        # L'autre faute : un hook git changé, qu'aucune demande ne cite.
        crochet = self.racine / ".socle/git-hooks/pre-commit"
        crochet.write_text(crochet.read_text() + "# à la main\n")
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="agent", base=base)
        r = Rapport()
        controles_cliquet.proteges(ctx, r)
        attente = [l for l in r.texte().splitlines() if "en attente de D-0001" in l]
        self.assertEqual(len(attente), 1, r.texte())
        self.assertIn("40 modification(s) en attente de D-0001", attente[0])
        self.assertEqual([c.chemin for c in r.erreurs("protege.fichiers")], [".socle/git-hooks/pre-commit"])
        self.assertIn(".socle/git-hooks/pre-commit", r.texte())

    def test_sous_la_ci_exigee_une_mise_a_jour_en_attente_se_commite(self):
        """D-0071 : les fichiers protégés d'une mise à jour attendaient non
        commités dans le conteneur de l'agent, où l'humain ne pouvait pas les
        lire. Sous une demande en attente, poussée, ils se commitent et se
        poussent si la branche par défaut exige la CI du socle ; la CI les
        refuse jusqu'à la réponse."""
        from socle import checks_ratchet as controles_cliquet, fingerprint as empreinte

        origine = self.racine.parent / (self.racine.name + "-origine.git")
        git(self.racine.parent, "init", "-q", "--bare", str(origine))
        self.addCleanup(shutil.rmtree, origine, ignore_errors=True)
        git(self.racine, "remote", "add", "origin", str(origine))
        pol = self.racine / ".socle/policy.toml"
        pol.write_text(pol.read_text().replace("[human]\n", '[human]\nrepo_url = "https://github.com/x/y"\n', 1))
        git(self.racine, "add", ".socle/policy.toml")
        git(self.racine, "commit", "-qm", "adresse du dépôt", "--no-verify")
        base = git(self.racine, "rev-parse", "HEAD").strip()
        cite = empreinte.courte(empreinte.fichier(self.racine / ".github/workflows/socle.yml"))
        demande = "memory/requests/D-0001-mise-a-jour.md"
        (self.racine / demande).write_text(
            "<!-- socle: couche=demandes zone=publique -->\n# D-0001 — La mise à jour du socle\n\n"
            f"> date : 2026-10-31\n\n## Décision demandée\n\nValider `.github/workflows/socle.yml` et `{cite}`.\n")
        git(self.racine, "add", demande)
        git(self.racine, "commit", "-qm", "la demande", "--no-verify")
        git(self.racine, "push", "-q", "--no-verify", "-u", "origin", "main")

        def juger(etage, exigee, tete=None, avant_push=False) -> Rapport:
            controles_cliquet._FUSION_GARDEE.clear()
            with unittest.mock.patch("socle.state.ci_exigee", return_value=(exigee, "main")):
                ctx = contexte.Contexte(config.Projet.charger(self.racine), etage=etage, base=base, tete=tete,
                                        avant_push=avant_push)
                r = Rapport()
                controles_cliquet.proteges(ctx, r)
                self.assertEqual(controles_cliquet.fusion_gardee(ctx.projet), exigee is True)
            return r

        r = juger("git", True)
        self.assertEqual([c.message for c in r.erreurs("protege.fichiers")], [])
        self.assertIn("elle se commite et se pousse", r.texte())
        self.assertIn("elle se commite et se pousse", juger("agent", True).texte())
        # Une CI non exigée, ou une protection inconnue : le commit attend.
        self.assertTrue(juger("git", False).erreurs("protege.fichiers"))
        self.assertTrue(juger("git", None).erreurs("protege.fichiers"))
        # La CI le refuse toujours.
        git(self.racine, "commit", "-qam", "la mise à jour", "--no-verify")
        self.assertTrue(juger("ci", True, git(self.racine, "rev-parse", "HEAD").strip()).erreurs("protege.fichiers"))
        tete = git(self.racine, "rev-parse", "HEAD").strip()
        # La plage que le hook avant push juge comme la CI le laisse partir,
        # sous la même condition que l'étage git.
        self.assertEqual(juger("ci", True, tete, avant_push=True).erreurs("protege.fichiers"), [])
        self.assertTrue(juger("ci", False, tete, avant_push=True).erreurs("protege.fichiers"))
        self.assertTrue(juger("ci", None, tete, avant_push=True).erreurs("protege.fichiers"))

    def test_l_etat_rappelle_l_approbation_jusqu_au_commit_suivant_de_l_agent(self):
        """B-0034, P7 : Théo a approuvé D-0012 dans son terminal, et ne
        retrouvait pas ce numéro dans la conversation : l'état le liste à
        l'agent, qui le cite, jusqu'à son commit suivant."""
        from socle import state as etat, human as humain

        git(self.racine, "commit", "-qm", "travail\n\nCo-Authored-By: Claude <noreply@anthropic.com>", "--allow-empty",
            "--no-verify")
        projet = config.Projet.charger(self.racine)
        self.assertIsNotNone(humain.dernier_commit_agent(projet))
        self.assertEqual(humain.fait_par_l_humain(projet), [])
        self.assertEqual(self.approuver(".github/workflows/socle.yml")[0], 0)
        faits = humain.fait_par_l_humain(projet)
        self.assertEqual(len(faits), 1)
        self.assertIn("D-0001 — ", faits[0].quoi)
        self.assertIn("écrit par l'humain lui-même depuis le dernier commit de l'agent : 1",
                      etat.calculer(projet, contenus=False))
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "approbation", "--no-verify")  # un commit de l'humain
        self.assertEqual(len(humain.fait_par_l_humain(projet)), 1)
        git(self.racine, "commit", "-qm", "suite\n\nSocle-Agent: claude-code", "--allow-empty", "--no-verify")
        self.assertEqual(humain.fait_par_l_humain(projet), [])

    def test_le_commit_refuse_rappelle_l_approbation_sans_planter(self):
        """Le rappel de l'approbation, ajouté au refus du hook avant commit
        (B-0034, P2), levait une NameError : ses guillemets fermaient la
        chaîne. L'humain recevait une trace au lieu de la consigne."""
        from socle import hooks

        git(self.racine, "add", "-A")
        with contextlib.redirect_stderr(io.StringIO()) as flux:
            code = hooks.git_pre_commit(config.Projet.charger(self.racine))
        self.assertEqual(code, 1)
        self.assertIn('approve --text "<raison>"', flux.getvalue())
        self.assertIn("Commit refusé", flux.getvalue())

    def test_sous_un_agent_l_approbation_refuse(self):
        """B-0044, L2 : défense en profondeur, au cas où le hook ne la
        reconnaîtrait pas (un lanceur écrit autrement)."""
        os.environ["CLAUDECODE"] = "1"
        code, erreurs = self.approuver(".github/workflows/socle.yml")
        self.assertEqual(code, 2)
        self.assertIn("réservé à l'humain", erreurs)
        self.assertFalse(list((self.racine / "memory/requests").glob("D-*.md")))

    def test_sans_liste_ni_confirmation_rien_n_est_approuve(self):
        erreurs = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(erreurs), \
                unittest.mock.patch("sys.stdin", io.StringIO("")):
            code = cli.cmd_approve(argparse.Namespace(root=str(self.racine), files=None, keys=None, text="x"))
        self.assertEqual(code, 2)
        self.assertIn("--yes", erreurs.getvalue())
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*-approbation-humaine.md")), [])

    def test_la_demande_ecrite_passe_les_controles_de_la_memoire(self):
        code, _ = self.approuver(".github/workflows/socle.yml")
        self.assertEqual(code, 0)
        demande = next((self.racine / "memory/requests").glob("D-*-approbation-humaine.md")).read_text()
        b1 = memoire.empreinte_entree(memoire.Memoire.charger(self.racine).entree("B-0001"))
        self.assertIn(f"B-0001@{b1}", demande)
        self.assertIn(f"(../../{config.Projet.charger(self.racine).dossier_moteur}/socle/FORMAT.md)", demande)
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="ci", base=self.base)
        r = Rapport()
        controles_memoire.references(ctx, r)
        controles_memoire.lectures(ctx, r)
        self.assertEqual([c.message for c in r.erreurs()], [])

    def test_rien_n_est_ecrit_pour_une_entree_ou_un_fichier_absents(self):
        code, erreurs = self.approuver(".socle/git-hooks/absent", texte="Accepté (B-0099)")
        self.assertEqual(code, 2)
        self.assertIn("cite B-0099", erreurs)
        self.assertIn("rien à approuver", erreurs)
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*-approbation-humaine.md")), [])


    def test_deux_approbations_sur_une_branche_ne_sont_pas_des_copies(self):
        """Le cas de B-0019 : une approbation pour le workflow et le hook, une
        autre pour le verrou ; le gabarit les fait se ressembler, et
        `docs.copie` refusait le commit."""
        from socle import checks_docs as controles_docs

        self.assertEqual(self.approuver(".github/workflows/socle.yml")[0], 0)
        verrou = self.racine / ".socle/engine.lock"
        verrou.write_text(verrou.read_text() + "# format noté\n")
        self.assertEqual(self.approuver(".socle/engine.lock", texte="Le verrou change (B-0001)")[0], 0)
        self.assertEqual(len(list((self.racine / "memory/requests").glob("D-*-approbation-humaine.md"))), 2)
        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="git", base=self.base)
        r = Rapport()
        controles_docs.copie(ctx, r)
        self.assertEqual([c.message for c in r.erreurs()], [])

    def nouvelle_demande(self, *args) -> tuple[int, str]:
        erreurs = io.StringIO()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(erreurs):
            code = cli.main(["--root", str(self.racine), "new", *args])
        return code, erreurs.getvalue()

    def test_la_demande_d_une_mise_a_jour_recoit_ses_lignes_d_empreinte(self):
        """B-0434 : chez chess, les 38 lignes de la demande qui approuvait sa
        mise à jour étaient extraites à la main de `socle check`, par `grep`
        et `sed`. `new request --protected` les écrit dans « Éléments
        cités », chacune avec l'empreinte que `protege.fichiers` attend."""
        from socle import checks_ratchet as controles_cliquet, fingerprint as empreinte, requests as demandes

        verrou = self.racine / ".socle/engine.lock"
        verrou.write_text(verrou.read_text() + "# format noté\n")
        self.assertEqual(self.nouvelle_demande("request", "Approuver la mise à jour du socle", "--protected")[0], 0)
        texte = next((self.racine / "memory/requests").glob("D-*.md")).read_text()
        projet = config.Projet.charger(self.racine)
        section = texte.split("## Éléments cités\n\n", 1)[1].split("\n\n", 1)[0].splitlines()
        attendues = [".github/workflows/socle.yml", ".socle/engine.lock"]
        self.assertEqual(section, [f"- `{f}` {empreinte.courte(empreinte.fichier(self.racine / f))}"
                                   for f in attendues])
        self.assertTrue(all(demandes.ligne_d_empreinte(l, projet.chemins_proteges(), self.racine) for l in section))
        # L'empreinte est celle que le refus cite, et le gabarit garde sa
        # place pour les autres éléments.
        r = Rapport()
        controles_cliquet.proteges(contexte.Contexte(projet, etage="agent", base=self.base), r)
        for ligne in section:
            self.assertTrue(any(ligne.split()[-1] in c.message for c in r.erreurs("protege.fichiers")))
        self.assertIn("<Chaque élément cité", texte)

    def test_un_fichier_protege_supprime_s_y_ecrit_par_son_mot(self):
        (self.racine / ".github/workflows/socle.yml").unlink()
        self.assertEqual(self.nouvelle_demande("request", "Approuver la suppression", "--protected")[0], 0)
        texte = next((self.racine / "memory/requests").glob("D-*.md")).read_text()
        self.assertIn("## Éléments cités\n\n- `.github/workflows/socle.yml` supprimé\n\n", texte)

    def test_sans_fichier_a_approuver_protected_refuse_sans_rien_ecrire(self):
        git(self.racine, "checkout", "--", ".github/workflows/socle.yml")
        code, erreurs = self.nouvelle_demande("request", "Approuver la mise à jour", "--protected")
        self.assertEqual(code, 2)
        self.assertIn("sans fichier protégé à approuver", erreurs)
        self.assertEqual(list((self.racine / "memory/requests").glob("D-*.md")), [])
        code, erreurs = self.nouvelle_demande("need", "Un besoin", "--protected")
        self.assertEqual(code, 2)
        self.assertIn("ne vaut que pour une demande", erreurs)
        self.assertEqual(list((self.racine / "memory/backlog").glob("B-0002-*.md")), [])

if __name__ == "__main__":
    unittest.main()


class TestInstallationEnCours(unittest.TestCase):
    """B-0096 : sur la pull request qui installe le socle, Théo a écrit son
    nom dans la politique ; la CI de la PR, qui juge depuis `main`, l'a
    acceptée, celle du push, qui juge depuis le push précédent, l'a refusée.
    Tant que la branche par défaut n'a pas le socle, la plage est
    l'installation."""

    def setUp(self):
        self.enterContext(unittest.mock.patch.dict(os.environ))
        os.environ.pop("CLAUDECODE", None)
        self.racine = Path(tempfile.mkdtemp(prefix="socle-installation-"))
        self.addCleanup(shutil.rmtree, self.racine, ignore_errors=True)
        git(self.racine, "init", "-q", "-b", "main")
        (self.racine / "README.md").write_text("# neuf\n")
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "départ", "--no-verify")
        git(self.racine, "checkout", "-q", "-b", "installation")
        with contextlib.redirect_stdout(io.StringIO()):
            installeur.installer(self.racine, "python", "@essai", source=MOTEUR)
        git(self.racine, "add", "-A")
        git(self.racine, "commit", "-qm", "installation", "--no-verify")
        self.base = git(self.racine, "rev-parse", "HEAD").strip()
        politique = self.racine / ".socle/policy.toml"
        texte = politique.read_text()
        politique.write_text(texte.replace('# name = "Prénom"', 'name = "Théo"') if '# name = "Prénom"' in texte
                             else texte + "# le nom de l'humain\n")
        git(self.racine, "commit", "-qam", "le nom de l'humain", "--no-verify")

    def juger(self) -> Rapport:
        from socle import checks_ratchet as controles_cliquet

        ctx = contexte.Contexte(config.Projet.charger(self.racine), etage="ci", base=self.base,
                                tete=git(self.racine, "rev-parse", "HEAD").strip())
        r = Rapport()
        controles_cliquet.proteges(ctx, r)
        return r

    def test_avant_la_fusion_un_fichier_protege_corrige_est_l_installation(self):
        from socle import checks_ratchet as controles_cliquet

        self.assertTrue(controles_cliquet.installation_en_cours(self.racine))
        r = self.juger()
        self.assertEqual(r.erreurs("protege.fichiers"), [])
        self.assertIn("installation en cours : la branche par défaut n'a pas encore le socle", r.texte())
        # L'installation fusionnée, un fichier protégé ne change plus sans validation.
        git(self.racine, "checkout", "-q", "main")
        git(self.racine, "merge", "-q", "--ff-only", "installation")
        self.assertFalse(controles_cliquet.installation_en_cours(self.racine))
        self.assertTrue(self.juger().erreurs("protege.fichiers"))

