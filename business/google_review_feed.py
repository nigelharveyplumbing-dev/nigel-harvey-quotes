"""Newest-first Google reviews from the connected Business Profile.

The checked public snapshot keeps the page useful before server credentials are
configured or while the provider is unavailable. Secrets never reach the HTML.
"""

from datetime import datetime, timezone
from functools import lru_cache
from html import escape
import json
import os
from pathlib import Path
from threading import Lock
import time
from urllib.parse import urlsplit

import requests

SNAPSHOT_PATH = Path(__file__).with_name("data") / "google_reviews.json"
FIELDS = ("review_id", "review_comment", "review_reviewer", "review_star_rating",
          "review_create_time", "review_update_time", "review_average_rating_total",
          "review_total_count")
_cache = {}
_lock = Lock()
_RATINGS = {"ONE": 1, "TWO": 2, "THREE": 3, "FOUR": 4, "FIVE": 5}


@lru_cache(maxsize=1)
def snapshot():
    return json.loads(SNAPSHOT_PATH.read_text(encoding="utf-8"))


def _date(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def _public_url(value):
    """Use only the known Google profile URL for these source links."""
    url = urlsplit(value)
    if url.scheme != "https" or url.hostname not in {"maps.google.com", "www.google.com"}:
        raise ValueError("Invalid Google review source")
    return escape(value, quote=True)


def _normalise(rows):
    reviews = {}
    for row in rows:
        review_id = row.get("review_id")
        rating = _RATINGS.get(row.get("review_star_rating"))
        if not review_id or rating is None:
            raise ValueError("Incomplete review data")
        _date(row["review_create_time"])
        reviews[review_id] = {
            "id": review_id, "author": row.get("review_reviewer") or "Google customer",
            "rating": rating, "text": row.get("review_comment") or "",
            "published_at": row["review_create_time"],
        }
    if not reviews:
        raise ValueError("No reviews returned")
    count = int(rows[0]["review_total_count"])
    rating = float(rows[0]["review_average_rating_total"])
    # A partial first page must not be presented as the newest full review list.
    if len(reviews) != count or not 0 <= rating <= 5:
        raise ValueError("Incomplete review list")
    return {"rating": rating, "count": count, "reviews": list(reviews.values()),
            "checked_at": datetime.now(timezone.utc).isoformat()}


def _feed():
    key = os.getenv("WINDSOR_REVIEWS_API_KEY", "").strip()
    account = os.getenv("WINDSOR_REVIEWS_ACCOUNT_ID", "").strip()
    if not key or not account:
        return snapshot()
    # Cache success for six hours and retry failures after fifteen minutes.
    # The lock also prevents simultaneous page requests multiplying API calls.
    with _lock:
        now = time.monotonic()
        identity = (key, account)
        if _cache.get("identity") == identity and now < _cache.get("retry_at", 0):
            return _cache.get("data") or snapshot()
        previous = _cache.get("data") if _cache.get("identity") == identity else None
        try:
            response = requests.get(
                "https://connectors.windsor.ai/google_my_business",
                params={"api_key": key, "select_accounts": account,
                        "fields": ",".join(FIELDS), "date_from": "2000-01-01",
                        "date_to": datetime.now(timezone.utc).date().isoformat(),
                        "_max_rows": 10000},
                timeout=8,
            )
            response.raise_for_status()
            data = _normalise(response.json()["data"])
        except Exception:
            # Provider exception messages can include the credential-bearing URL.
            print("Google review feed unavailable; using last checked reviews", flush=True)
            _cache.update(identity=identity, data=previous, retry_at=now + 900)
            return previous or snapshot()
        _cache.update(identity=identity, data=data, retry_at=now + 21600)
        return data


def latest_reviews_html(reviews_url):
    """Opt-in source preserves the existing Places fallback until deployment."""
    if os.getenv("GOOGLE_REVIEW_SOURCE", "") != "business_profile":
        return ""
    data = _feed()
    url = _public_url(reviews_url)
    reviews = sorted(data["reviews"], key=lambda r: _date(r["published_at"]), reverse=True)[:5]
    cards = []
    for review in reviews:
        author = escape(review["author"])
        published = _date(review["published_at"])
        text = review["text"]
        # Native disclosure keeps long reviews readable on mobile without JS.
        if len(text) > 330:
            end = text.rfind(" ", 0, 300)
            body = (f'<p class="review-excerpt">{escape(text[:end])}…</p>'
                    '<details class="review-full"><summary>Read full review</summary>'
                    f'<p class="review-text">{escape(text)}</p></details>')
        else:
            body = f'<p class="review-text">{escape(text)}</p>' if text else ""
        stars = int(review["rating"])
        cards.append(
            '<article class="google-review-card">'
            f'<div class="review-author"><div class="review-avatar review-avatar-fallback" aria-hidden="true">{escape(review["author"][:1])}</div>'
            f'<div><strong>{author}</strong><div class="review-meta">'
            f'<span class="mini-stars" aria-label="{stars} out of 5 stars">{"★" * stars}{"☆" * (5-stars)}</span> '
            f'<time datetime="{published.date().isoformat()}">{published.strftime("%d %B %Y")}</time></div></div></div>'
            f'{body}<a class="review-source" href="{url}" target="_blank" rel="noopener">View on Google</a></article>'
        )
    checked = _date(data["checked_at"]).strftime("%d %B %Y")
    return (
        '<div class="google-brand"><img src="https://www.gstatic.com/images/branding/googlelogo/1x/googlelogo_color_74x24dp.png" alt="Google"></div>'
        '<h2>Customer reviews</h2>'
        f'<div class="google-rating"><strong>{float(data["rating"]):.1f}</strong><span class="stars">★★★★★</span>'
        f'<span>{int(data["count"]):,} Google reviews</span></div>'
        f'<div class="google-review-grid">{"".join(cards)}</div>'
        f'<p class="review-note">Google reviews, newest first. Last checked {checked}.</p>'
        f'<a class="btn" href="{url}" target="_blank" rel="noopener">Read all Google Reviews</a>'
    )
