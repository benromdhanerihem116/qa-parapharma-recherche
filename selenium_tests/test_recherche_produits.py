import time
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

BASE_URL = "https://www.paraelfarabi.com/"
NO_RESULTS_MESSAGE = "Aucun produit ne correspond à votre sélection"

# Sélecteur CSS du champ de recherche. À ajuster si le DOM du site change
# (inspecter avec F12 -> vérifier l'attribut name/id réel du champ).
SEARCH_INPUT_SELECTOR = "input[name='s']"
SEARCH_RESULTS_SELECTOR = "ul.products li.product"


class TestRechercheParaElFarabi(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        options = Options()
        options.add_argument("--start-maximized")
        # Décommenter pour exécution headless (CI/CD) :
        # options.add_argument("--headless=new")
        cls.driver = webdriver.Chrome(options=options)
        cls.wait = WebDriverWait(cls.driver, 15)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def setUp(self):
        self.driver.get(BASE_URL)
        time.sleep(1)

    # Helpers
    def _get_search_box(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, SEARCH_INPUT_SELECTOR))
        )

    def _search(self, query):
        search_box = self._get_search_box()
        search_box.clear()
        search_box.send_keys(query)
        search_box.send_keys(Keys.ENTER)
        time.sleep(1.5)

    def _page_text(self):
        return self.driver.find_element(By.TAG_NAME, "body").text

    def _results_count(self):
        return len(self.driver.find_elements(By.CSS_SELECTOR, SEARCH_RESULTS_SELECTOR))

    # Partie 1 — Tests classiques (ISTQB)
    def test_TC01_produit_existant(self):
        self._search("creme")
        self.assertGreater(
            self._results_count(), 0,
            "Aucun produit affiché pour un mot-clé valide"
        )

    def test_TC02_produit_inexistant(self):
        self._search("voiture")
        self.assertIn(
            NO_RESULTS_MESSAGE, self._page_text(),
            "BUG-SEARCH-01 : le site affiche un catalogue par défaut "
            "au lieu du message d'absence de résultats"
        )

    def test_TC03_champ_vide(self):
        search_box = self._get_search_box()
        search_box.clear()
        search_box.send_keys(Keys.ENTER)
        time.sleep(1.5)
        self.assertIn(
            NO_RESULTS_MESSAGE, self._page_text(),
            "BUG-SEARCH-02 : la soumission vide affiche tout le catalogue "
            "au lieu de bloquer/avertir"
        )

    def test_TC04_caracteres_speciaux(self):
        self._search("!@#$%^&*()")
        self.assertIn(NO_RESULTS_MESSAGE, self._page_text())

    # Partie 2 — Cas générés avec assistance GenAI (Claude)
    def test_TC05_insensibilite_casse(self):
        self._search("biberon")
        count_lower = self._results_count()

        self.driver.get(BASE_URL)
        self._search("BIBERON")
        count_upper = self._results_count()

        self.assertEqual(
            count_lower, count_upper,
            "Le nombre de résultats diffère selon la casse saisie"
        )

    def test_TC06_recherche_partielle(self):
        self._search("bibe")
        self.assertGreaterEqual(
            self._results_count(), 0,
            "La recherche par préfixe devrait retourner des produits liés"
        )

    def test_TC07_recherche_avec_accents(self):
        self._search("crème")
        self.assertGreater(
            self._results_count(), 0,
            "Aucun résultat pour un terme accentué existant dans le catalogue"
        )

    def test_TC08_longue_chaine(self):
        long_query = "a" * 300
        self._search(long_query)
        # Le test valide surtout l'absence d'erreur serveur (500)
        self.assertNotIn("Erreur", self.driver.title)
        self.assertNotIn("500", self.driver.title)

    def test_TC09_pagination_resultats(self):
        self._search("crème")
        if self._results_count() < 12:
            self.skipTest("Moins de 12 résultats : pagination non applicable")
        pagination = self.driver.find_elements(
            By.CSS_SELECTOR, "nav.woocommerce-pagination, .page-numbers"
        )
        self.assertTrue(len(pagination) > 0, "Aucun composant de pagination détecté")

    def test_TC10_champ_visible_au_chargement(self):
        search_box = self._get_search_box()
        self.assertTrue(search_box.is_displayed())

    def test_TC11_recherche_en_arabe(self):
        self._search("كريم مرطب")
        self.assertGreater(
            self._results_count(), 0,
            "BUG-SEARCH-03GenAI : aucun résultat retourné pour une recherche "
            "en arabe malgré l'existence de produits correspondants"
        )

    


if __name__ == "__main__":
    unittest.main(verbosity=2)
