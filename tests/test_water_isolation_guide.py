"""Read-only checks for the public emergency water-isolation article."""
import unittest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient
from local_browser_server import disposable_app


GUIDE = "/advice/how-to-turn-off-water"


class WaterIsolationGuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sandbox = disposable_app(
            "water-guide-test-only", "isolated-password",
            projects_as_drafts=False, advice_as_drafts=False,
        )
        cls.module, cls.root = cls.sandbox.__enter__()
        cls.addClassCleanup(cls.sandbox.__exit__, None, None, None)
        cls.client = TestClient(cls.module.app)
        cls.client.__enter__()
        cls.addClassCleanup(cls.client.__exit__, None, None, None)

    def test_public_article_rendering_and_safety(self):
        response = self.client.get(GUIDE)
        self.assertEqual(response.status_code, 200)
        html = BeautifulSoup(response.text, "html.parser")
        self.assertEqual(len(html.select("h1")), 1)
        self.assertEqual(
            html.select_one("link[rel=canonical]")["href"],
            "https://www.nigelharveyplumbing.co.uk" + GUIDE,
        )
        self.assertEqual(len(html.select("figure.advice-instruction-figure svg")), 6)
        self.assertEqual(len(html.select("figure.advice-instruction-figure figcaption")), 6)
        self.assertTrue(all(image.get("aria-label") for image in html.select("figure.advice-instruction-figure svg")))
        text = html.get_text(" ")
        for phrase in ["stored", "electrical", "Step 1", "Step 6", "shared", "not force"]:
            self.assertIn(phrase, text)
        self.assertNotIn("noindex", response.headers.get("x-robots-tag", "").lower())
        self.assertIn(GUIDE, self.client.get("/advice").text)
        self.assertIn(GUIDE, self.client.get("/sitemap.xml").text)

    def test_emergency_pages_have_short_contextual_links(self):
        for path in [
            "/emergency-plumber-surrey",
            "/emergency-plumber-worplesdon",
            "/emergency-plumber-burpham",
            "/emergency-plumber-shalford",
            "/leak-repair-guildford",
        ]:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn(f'href="{GUIDE}"', response.text)
                self.assertEqual(BeautifulSoup(response.text, "html.parser").select("a[href='" + GUIDE + "']")[0].get("href"), GUIDE)
                self.assertEqual(response.text.count("Step 1 — Find the internal"), 0)
        self.assertIn("A leak in a flat or on a shared water supply",
                      self.client.get("/emergency-plumber-worplesdon").text)

    def test_old_article_and_links_remain(self):
        original = self.client.get("/advice/shower-replacement-waterproofing-rebuild")
        self.assertEqual(original.status_code, 200)
        self.assertIn("Merrow ensuite", original.text)
        for href in ["/", "/advice", "/emergency-plumber-surrey",
                     "/general-plumbing-surrey", "/plumber-guildford"]:
            self.assertEqual(self.client.get(href).status_code, 200)
