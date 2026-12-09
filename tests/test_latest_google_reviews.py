"""Review source ordering, failure recovery and public text safety."""
import contextlib
import io
import importlib.util
import os
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

from bs4 import BeautifulSoup
spec = importlib.util.spec_from_file_location(
    "google_review_feed_under_test",
    Path(__file__).resolve().parents[1] / "business/google_review_feed.py")
feed = importlib.util.module_from_spec(spec)
spec.loader.exec_module(feed)


class LatestGoogleReviewsTests(unittest.TestCase):
    def setUp(self):
        feed._cache.clear()
        self.env = patch.dict(os.environ, {
            "GOOGLE_REVIEW_SOURCE": "business_profile", "WINDSOR_REVIEWS_API_KEY": "",
            "WINDSOR_REVIEWS_ACCOUNT_ID": "",
        })
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_checked_reviews_include_latest_three_and_full_katie_text(self):
        with patch.object(feed.requests, "get") as fetch:
            page = BeautifulSoup(feed.latest_reviews_html("https://maps.google.com/maps?cid=10784369675639695050"), "html.parser")
        fetch.assert_not_called()
        cards = page.select(".google-review-card")
        self.assertEqual(len(cards), 5)
        self.assertEqual(cards[0].select_one("strong").text, "Tim Chambers")
        self.assertEqual(cards[1].select_one("strong").text, "Mafalda Mendonca")
        self.assertEqual(cards[2].select_one("strong").text, "Darren McBride")
        self.assertEqual(cards[3].select_one("strong").text, "Katie Berry")
        self.assertEqual(cards[4].select_one("strong").text, "Alex Bayman")
        self.assertEqual(cards[3].select_one("details .review-text").text,
                         next(r["text"] for r in feed.snapshot()["reviews"] if r["author"] == "Katie Berry"))
        self.assertIn("14 Google reviews", page.text)
        self.assertEqual(feed.snapshot()["count"], len(feed.snapshot()["reviews"]))
        self.assertEqual(len({r["id"] for r in feed.snapshot()["reviews"]}), 14)
        self.assertIn("Last checked", page.text)

    def rows(self):
        return [dict(review_id="older", review_reviewer="Older", review_comment="Good",
                     review_star_rating="TWO", review_create_time="2026-10-01T12:00:00Z",
                     review_total_count=2, review_average_rating_total=3.5),
                dict(review_id="newer", review_reviewer="New <customer>", review_comment="Thanks <script>alert(1)</script>",
                     review_star_rating="FIVE", review_create_time="2026-11-29T12:00:00Z",
                     review_total_count=2, review_average_rating_total=3.5)]

    def test_connected_feed_refreshes_orders_and_caches_without_filtering_ratings(self):
        response = Mock()
        response.json.return_value = {"data": self.rows()}
        with patch.dict(os.environ, {"WINDSOR_REVIEWS_API_KEY": "secret-test-key",
                                     "WINDSOR_REVIEWS_ACCOUNT_ID": "locations/synthetic"}), \
                patch.object(feed.requests, "get", return_value=response) as fetch:
            html = feed.latest_reviews_html("https://maps.google.com/maps?cid=123")
            again = feed.latest_reviews_html("https://maps.google.com/maps?cid=123")
        self.assertEqual(html, again)
        fetch.assert_called_once()
        self.assertEqual(fetch.call_args.kwargs["params"]["select_accounts"], "locations/synthetic")
        self.assertLess(html.index("New &lt;customer&gt;"), html.index("<strong>Older"))
        self.assertIn("&lt;script&gt;", html)
        self.assertNotIn("<script>", html)
        self.assertNotIn("secret-test-key", html)
        self.assertIn('aria-label="2 out of 5 stars"', html)

    def test_provider_failure_uses_checked_snapshot_and_redacts_secrets(self):
        out = io.StringIO()
        with patch.dict(os.environ, {"WINDSOR_REVIEWS_API_KEY": "secret-test-key",
                                     "WINDSOR_REVIEWS_ACCOUNT_ID": "locations/synthetic"}), \
                patch.object(feed.requests, "get", side_effect=RuntimeError("URL?api_key=secret-test-key")) as fetch, \
                contextlib.redirect_stdout(out):
            html = feed.latest_reviews_html("https://maps.google.com/maps?cid=123")
            feed.latest_reviews_html("https://maps.google.com/maps?cid=123")
        fetch.assert_called_once()
        self.assertIn("Katie Berry", html)
        self.assertNotIn("secret-test-key", html + out.getvalue())

    def test_partial_lists_and_pending_payloads_never_replace_checked_data(self):
        with self.assertRaises(ValueError):
            feed._normalise(self.rows()[:1])
        response = Mock()
        response.json.return_value = {"status": "pending"}
        with patch.dict(os.environ, {"WINDSOR_REVIEWS_API_KEY": "synthetic",
                                     "WINDSOR_REVIEWS_ACCOUNT_ID": "locations/synthetic"}), \
                patch.object(feed.requests, "get", return_value=response):
            self.assertIn("Katie Berry", feed.latest_reviews_html("https://maps.google.com/maps?cid=123"))

    def test_invalid_source_url_is_rejected(self):
        with self.assertRaises(ValueError):
            feed.latest_reviews_html("javascript:alert(1)")

    def test_places_source_keeps_legacy_fallback(self):
        with patch.dict(os.environ, {"GOOGLE_REVIEW_SOURCE": ""}):
            self.assertEqual(feed.latest_reviews_html("https://maps.google.com/maps?cid=123"), "")
