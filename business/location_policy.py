"""Public SEO location policy; retained content is never deleted."""
ACTIVE_OVERVIEW_AREAS = frozenset({"guildford", "merrow", "burpham"})
ACTIVE_SERVICE_AREAS = frozenset({"guildford", "burpham", "merrow"})
CONSOLIDATED_SERVICES = {
    "/emergency-plumber-surrey": "/emergency-plumber-guildford",
    "/bathroom-plumbing-surrey": "/bathroom-plumbing-guildford",
}

def overview_active(area: str) -> bool:
    return area.lower() in ACTIVE_OVERVIEW_AREAS

def service_active(area: str) -> bool:
    return area.lower() in ACTIVE_SERVICE_AREAS

def indexing_headers(active: bool) -> dict:
    return {}  # Navigation priority does not determine indexability.
