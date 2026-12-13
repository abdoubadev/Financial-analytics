"""Tests unitaires des indicateurs financiers, sans base de données."""

import unittest
from decimal import Decimal

from indicateurs import (
    calculer_endettement,
    calculer_liquidite,
    calculer_marge_nette,
    calculer_moyenne_mobile,
    calculer_rendement_boursier,
)

D = Decimal


class TestIndicateursFinanciers(unittest.TestCase):
    def test_marge_nette_beneficiaire(self):
        self.assertEqual(calculer_marge_nette(D("150"), D("1000")), D("15"))

    def test_marge_nette_deficitaire(self):
        self.assertEqual(calculer_marge_nette(D("-25"), D("1000")), D("-2.5"))

    def test_marge_nette_chiffre_affaires_nul(self):
        with self.assertRaises(ValueError):
            calculer_marge_nette(D("150"), D("0"))

    def test_liquidite_generale(self):
        self.assertEqual(calculer_liquidite(D("250"), D("100")), D("2.5"))

    def test_liquidite_passifs_nuls(self):
        with self.assertRaises(ValueError):
            calculer_liquidite(D("250"), D("0"))

    def test_endettement(self):
        self.assertEqual(calculer_endettement(D("300"), D("400")), D("0.75"))

    def test_endettement_sans_capitaux_propres(self):
        with self.assertRaises(ValueError):
            calculer_endettement(D("300"), D("0"))

    def test_rendement_positif(self):
        self.assertEqual(calculer_rendement_boursier(D("80"), D("100")), D("25"))

    def test_rendement_negatif(self):
        self.assertEqual(calculer_rendement_boursier(D("100"), D("80")), D("-20"))

    def test_rendement_cours_initial_nul(self):
        with self.assertRaises(ValueError):
            calculer_rendement_boursier(D("0"), D("80"))

    def test_moyenne_mobile_des_derniers_cours(self):
        cours = [D("10"), D("20"), D("30"), D("40")]
        self.assertEqual(calculer_moyenne_mobile(cours, 2), D("35"))

    def test_moyenne_mobile_sur_un_cours(self):
        self.assertEqual(calculer_moyenne_mobile([D("12.34")], 1), D("12.34"))

    def test_moyenne_mobile_precision_decimale(self):
        cours = [D("0.1"), D("0.2"), D("0.3")]
        self.assertEqual(calculer_moyenne_mobile(cours, 3), D("0.2"))

    def test_moyenne_mobile_periode_invalide(self):
        for periode in (0, -1):
            with self.subTest(periode=periode):
                with self.assertRaises(ValueError):
                    calculer_moyenne_mobile([D("10")], periode)

    def test_moyenne_mobile_donnees_insuffisantes(self):
        for cours in ([], [D("10")]):
            with self.subTest(cours=cours):
                with self.assertRaises(ValueError):
                    calculer_moyenne_mobile(cours, 2)


if __name__ == "__main__":
    unittest.main()
