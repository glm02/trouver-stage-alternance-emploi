import subprocess
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).parents[1] / "skills/trouver-stage-alternance-emploi"
SCRIPT = SKILL / "scripts/verifier_crm.py"
sys.path.insert(0, str(SCRIPT.parent))
from verifier_crm import verifier

VALIDE = {"entreprise": "Exemple", "contact": "Camille", "mail": "rh@example.com",
          "statut_mail": "publie", "source": "https://example.com", "etat": "a_trier"}


class VerifierCrm(unittest.TestCase):
    def test_modele_valide(self):
        r = subprocess.run([sys.executable, SCRIPT, SKILL / "modeles/crm.csv"])
        self.assertEqual(r.returncode, 0)

    def test_mail_devine_bloque_au_brouillon(self):
        self.assertEqual(verifier([{**VALIDE, "statut_mail": "devine"}]), [])
        self.assertTrue(verifier([{**VALIDE, "statut_mail": "devine", "etat": "brouillon"}]))

    def test_doublon_sans_tenir_compte_de_la_casse(self):
        self.assertIn("doublon", verifier([VALIDE, {**VALIDE, "mail": "RH@example.com"}])[0])

    def test_envoi_exige_une_date_iso(self):
        self.assertTrue(verifier([{**VALIDE, "etat": "envoye"}]))
        self.assertTrue(verifier([{**VALIDE, "etat": "envoye", "envoye_le": "24/11/2026"}]))
        self.assertEqual(verifier([{**VALIDE, "etat": "envoye", "envoye_le": "2026-11-24"}]), [])

    def test_mail_absent(self):
        self.assertEqual(verifier([{**VALIDE, "mail": "", "statut_mail": "absent"}]), [])
        self.assertTrue(verifier([{**VALIDE, "mail": ""}]))


if __name__ == "__main__":
    unittest.main()
