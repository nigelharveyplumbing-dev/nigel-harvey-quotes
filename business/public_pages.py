"""Public SEO page content and renderers. Routes and authentication stay in app.py."""

import json
from html import escape
from pathlib import Path
from fastapi import Request
from business.config import (COMPANY_NAME, COMPANY_EMAIL, COMPANY_PHONE, COMPANY_PHONE_TEL, GOOGLE_BUSINESS_PROFILE_URL, GOOGLE_RATING_VALUE, GOOGLE_REVIEW_COUNT, GOOGLE_REVIEWS_URL, GOOGLE_REVIEW_1_TEXT, GOOGLE_REVIEW_1_AUTHOR, GOOGLE_REVIEW_2_TEXT, GOOGLE_REVIEW_2_AUTHOR, GOOGLE_REVIEW_3_TEXT, GOOGLE_REVIEW_3_AUTHOR)
from business.public_layout import render_shared_public_page
from business.local_service_guidance import LOCAL_GUIDANCE
from business.location_policy import overview_active, service_active

def build_homepage_faq_schema() -> str:
    faq_items = [
        {
            "@type": "Question",
            "name": "What plumbing jobs can I ask about?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Leaks, taps, toilets, bathrooms, showers, radiators, valves, pipework and other domestic plumbing work. Describe the job so Nigel can say whether it fits."
            }
        },
        {
            "@type": "Question",
            "name": "Can I call about a plumbing problem overnight?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Emergency callouts may be available overnight, but I may not answer while asleep. Please call or leave a message with your postcode and the problem. Response times and attendance are subject to availability."
            }
        },
        {
            "@type": "Question",
            "name": "Can I send photos of the problem?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Yes. You can add photos in WhatsApp after opening the conversation. Please do not send a video unless Nigel asks for one."
            }
        },
        {
            "@type": "Question",
            "name": "Do you work outside Guildford?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "I consider jobs across Surrey and South West London, depending on the location and work involved. Send your postcode and job details so I can confirm whether I can help."
            }
        },
        {
            "@type": "Question",
            "name": "What happens after I request a quote?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Your details enter Nigel’s enquiries list. He can review them and contact you using your preferred method to discuss the next step. Submission does not confirm a booking."
            }
        },
    ]
    return json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": faq_items}, ensure_ascii=False)


def build_homepage_business_schema(canonical_home: str) -> str:
    return json.dumps(public_business_entity(canonical_home), ensure_ascii=False)


def public_business_entity(canonical_home: str) -> dict:
    """One service-area business identity across the public website.

    The registered office is used for company paperwork, not advertised as a
    customer-facing plumbing premises. Google reviews remain visible in the
    page UI but are not marked up as self-serving ratings.
    """
    return {
        "@context": "https://schema.org",
        "@type": "Plumber",
        "@id": canonical_home + "#business",
        "name": "Nigel Harvey Plumbing",
        "legalName": COMPANY_NAME,
        "telephone": "+44" + COMPANY_PHONE_TEL[1:],
        "email": COMPANY_EMAIL,
        "location": {"@type": "Place", "name": "Guildford, Surrey"},
        "areaServed": ["Guildford", "Burpham", "Merrow"],
        "url": canonical_home,
        "logo": {"@type": "ImageObject", "url": canonical_home + "site-images/nigel-harvey-logo.png", "width": 430, "height": 130},
        "hasMap": GOOGLE_BUSINESS_PROFILE_URL,
        "sameAs": [GOOGLE_BUSINESS_PROFILE_URL],
        "description": "Nigel Harvey Plumbing is a Guildford-based domestic plumbing service operated by Nigel Harvey, providing local Guildford general plumbing, bathrooms, leaks, pipework and repairs, with out-of-hours emergency callouts subject to availability.",
    }


def build_reviews_badge_html() -> str:
    if GOOGLE_RATING_VALUE and GOOGLE_REVIEW_COUNT:
        reviews_link = escape(GOOGLE_REVIEWS_URL, quote=True)
        return f'<a href="{reviews_link}" target="_blank" rel="noopener noreferrer">Google rating {escape(GOOGLE_RATING_VALUE)}/5</a><span>{escape(GOOGLE_REVIEW_COUNT)} Google reviews</span>'
    return '<span>Trusted local Surrey plumber</span><span>Ask about recent customer feedback</span>'


def build_reviews_section_html() -> str:
    if GOOGLE_RATING_VALUE and GOOGLE_REVIEW_COUNT:
        cards = []
        for text_value, author in [
            (GOOGLE_REVIEW_1_TEXT, GOOGLE_REVIEW_1_AUTHOR),
            (GOOGLE_REVIEW_2_TEXT, GOOGLE_REVIEW_2_AUTHOR),
            (GOOGLE_REVIEW_3_TEXT, GOOGLE_REVIEW_3_AUTHOR),
        ]:
            if text_value and author:
                cards.append(
                    f'<div class="card faq"><h3>{escape(author)}</h3><p>“{escape(text_value)}”</p></div>'
                )
        if not cards:
            cards.append('<div class="card faq"><h3>Google customer feedback</h3><p>Strong review signals help build trust with both customers and search engines. Add your three best Google reviews here to strengthen the homepage further.</p></div>')
        reviews_link = escape(GOOGLE_REVIEWS_URL, quote=True)
        return (
            '<div class="wrap section"><h2>Google reviews</h2>'
            f'<p class="copy">Nigel Harvey Ltd currently shows a Google rating of {escape(GOOGLE_RATING_VALUE)}/5 from {escape(GOOGLE_REVIEW_COUNT)} reviews. '
            f'<a href="{reviews_link}" target="_blank" rel="noopener noreferrer">Read the latest Google reviews</a>.</p>'
            f'<div class="grid3">{"".join(cards)}</div></div>'
        )
    return (
        '<div class="wrap section"><h2>Trusted local plumber in Surrey</h2>'
        '<p class="copy">Nigel Harvey Ltd is a local plumbing and heating company serving Surrey and surrounding areas. We focus on providing reliable service, clear communication and quality workmanship on every job.</p></div>'
    )


SEO_CSS = (Path(__file__).resolve().parents[1] / "static/public_seo.css").read_text(encoding="utf-8")


LOCATION_PAGES = [
    {"slug":"guildford","name":"Guildford"},
    {"slug":"woking","name":"Woking"},
    {"slug":"farnham","name":"Farnham"},
    {"slug":"godalming","name":"Godalming"},
    {"slug":"camberley","name":"Camberley"},
    {"slug":"aldershot","name":"Aldershot"},
    {"slug":"leatherhead","name":"Leatherhead"},
    {"slug":"epsom","name":"Epsom"},
    {"slug":"farnborough","name":"Farnborough"},
    {"slug":"fairlands","name":"Fairlands"},
    {"slug":"worplesdon","name":"Worplesdon"},
    {"slug":"merrow","name":"Merrow"},
    {"slug":"burpham","name":"Burpham"},
    {"slug":"shalford","name":"Shalford"},
]


# Keep links on individual service/town pages focused on related areas instead
# of repeating every town on all 52 pages. County hubs still link to the full
# service-area matrix, and every existing published URL remains available.
# These are navigation choices, not claims of a local office or guaranteed visit.
LOCAL_SERVICE_NEARBY_AREAS = {
    "guildford": ("merrow", "burpham", "shalford", "worplesdon"),
    "woking": ("worplesdon", "fairlands", "guildford", "camberley"),
    "farnham": ("aldershot", "godalming", "camberley", "guildford"),
    "godalming": ("shalford", "guildford", "farnham", "merrow"),
    "camberley": ("aldershot", "woking", "farnham", "guildford"),
    "aldershot": ("farnham", "camberley", "guildford", "godalming"),
    "leatherhead": ("epsom", "guildford", "woking"),
    "epsom": ("leatherhead", "guildford", "woking"),
    "fairlands": ("worplesdon", "burpham", "guildford", "woking"),
    "worplesdon": ("fairlands", "burpham", "guildford", "woking"),
    "merrow": ("guildford", "burpham", "shalford", "godalming"),
    "burpham": ("guildford", "merrow", "worplesdon", "fairlands"),
    "shalford": ("guildford", "godalming", "merrow", "burpham"),
}
LOCAL_SERVICE_AREA_NAMES = {item["slug"]: item["name"] for item in LOCATION_PAGES}


# Owner-confirmed area overviews only. Keep these separate from the Surrey
# service/location matrix so six area pages do not generate dozens of promises.
SOUTH_WEST_LONDON_PAGES = [
    {"slug": "richmond", "name": "Richmond", "planning": "For a Richmond bathroom or shower update, say which fittings are being replaced and whether the layout will change. Photographs of the existing fittings and visible pipework help distinguish a replacement from work that needs a visit before quoting."},
    {"slug": "kingston", "name": "Kingston upon Thames", "planning": "For a Kingston tap, toilet or waste repair, describe the fitting and what is happening: dripping, running, leaking or not flushing. Say whether water is still escaping and send a photograph of the safely visible fitting."},
    {"slug": "wimbledon", "name": "Wimbledon", "planning": "For a Wimbledon tap or shower problem, explain whether it affects hot water, cold water or both, and whether it happens at one fitting or several. A photograph of the tap or shower and a description of any dripping or noise can help plan the next step."},
    {"slug": "putney", "name": "Putney", "planning": "For plumbing work in a Putney flat, include the floor, access arrangements and whether an individual water isolation point is known. If a repair might need a shared supply turned off, explain any building-management arrangements before a visit is agreed."},
    {"slug": "merton", "name": "Merton", "planning": "For an enquiry in Merton, send the postcode and the specific neighbourhood as well as the job description. The borough includes Wimbledon and Morden, which also have their own pages below; the address helps Nigel confirm travel and availability."},
    {"slug": "morden", "name": "Morden", "planning": "For a Morden radiator or towel-rail replacement, send the current dimensions, photographs of the valves and visible pipework, and say whether the new fitting will stay in the same position. Nigel can discuss the plumbing work and any preparation needed."},
]


SERVICE_PAGES = [
    {"slug":"emergency-plumber-surrey","title":"Emergency Plumbing Callouts in Surrey","meta":"Emergency plumbing in Surrey, including overnight, subject to availability. Call or leave a message with your postcode and problem.","heading":"Emergency Plumbing Callouts in Surrey","intro":"Water escaping from a pipe or fitting, a failed toilet or another pressing plumbing issue? Emergency and out-of-hours callouts may be available, including overnight. Call or leave a message with your postcode and the problem. Nigel may not answer immediately, and attendance is subject to availability. For a significant leak, isolate the water if it is safe to do so.","body":"Explain where the problem is, whether water is still escaping and what you have safely been able to isolate. Your postcode helps Nigel confirm whether he can attend. Overnight attendance is not guaranteed; response and timing depend on availability, the issue and location. An online form can provide details, but a call is better for a time-sensitive problem.","keywords":"urgent plumber Surrey, plumbing leak Surrey, burst pipe Guildford"},
    {"slug":"general-plumbing-surrey","title":"General Plumbing in Guildford","meta":"Guildford-based plumber for general plumbing, replacement taps and sinks, outside taps, radiators, pipework installations and repairs in Guildford.","heading":"General Plumbing & Installations in Guildford","intro":"Nigel handles domestic plumbing repairs and planned fitting work: replacement taps, kitchen sinks and basins, outside taps, radiator valves, leaks, waste connections and pipework alterations in Guildford.","body":"Say whether you need a new installation, replacement fitting or repair, and describe the existing plumbing. Send the postcode and any relevant fitting details or photographs; Nigel can then discuss the scope, access, materials and charges before arranging work.","keywords":"general plumbing Guildford, plumber Guildford, plumbing installations Guildford"},
    {"slug":"bathroom-plumbing-surrey","title":"Bathroom Fitting & Refits in Surrey","meta":"Bathroom fitting and renovations in Surrey. Discuss refits, shower installations, sanitaryware, plumbing and tiling with Guildford-based Nigel.","heading":"Bathroom Fitting & Renovations in Surrey","intro":"Planning a new bathroom, renovation or shower installation? Nigel can discuss full bathroom refits, replacement sanitaryware, shower fittings, tiling and the first- and second-fix plumbing involved, as well as smaller bathroom updates.","body":"Tell Nigel whether you are planning a complete bathroom refurbishment or replacing a shower, basin, toilet or bath. Share the postcode, room dimensions, proposed layout and any fitting details to discuss access, pipework changes, waterproofing and the scope of a quotation.","keywords":"bathroom fitter Surrey, bathroom fitting Surrey, bathroom renovation Surrey"},
    {"slug":"heating-repairs-surrey","title":"Radiator Plumbing in Guildford","meta":"Radiator, valve, towel radiator and heating pipework plumbing in Guildford. Discuss the work with Nigel.","heading":"Radiator Plumbing in Guildford","intro":"Nigel can help with plumbing-related heating work such as radiators, towel radiators, valves and associated pipework. Describe which rooms and fittings are affected.","body":"For a radiator enquiry, say whether the issue is a valve, a leak or a planned replacement, and whether the pipework position will change. Nigel can discuss the practical plumbing work required.","keywords":"radiator plumber Guildford, radiator valves Guildford, heating pipework"},
]

PRIMARY_LOCATION_NOTES = {
    "farnham": {
        "intro": "For plumbing work in Farnham, send the postcode and say whether you need a repair or a planned fitting change. Nigel travels from Guildford and will confirm the location, work and availability before agreeing a visit.",
        "detail": "For a sink or basin problem, distinguish slow drainage from water leaking out of a connection. Stop using a fitting that spills water and photograph the visible trap or pipe without dismantling it. For a planned replacement, send the proposed product details as well as the existing fitting.",
        "nearby": "Godalming, Aldershot and nearby areas",
        "related": ("/leak-repair-farnham", "Leak repair in Farnham"),
    },
    "worplesdon": {
        "intro": "Nigel is based in Guildford and considers domestic plumbing enquiries in Worplesdon. Send the full job postcode and describe the fitting, so coverage and the next step can be confirmed before a visit.",
        "detail": "For work in a flat or on shared pipework, mention the floor, who can authorise isolation and any access arrangements. For planned bathroom work, a sketch of fitting positions and the order of work with other trades helps establish the plumbing scope.",
        "nearby": "Fairlands, Guildford and surrounding areas",
        "related": ("/bathroom-plumbing-worplesdon", "Planning bathroom plumbing in Worplesdon"),
    },
    "merrow": {
        "intro": "For plumbing repairs or a bathroom project in Merrow, contact Guildford-based Nigel with the postcode and job details. The published Merrow ensuite renovation provides a real example of his bathroom preparation and fitting work.",
        "detail": "That ensuite included wall reconstruction, waterproof boarding, shower and sanitaryware plumbing, tiling and a towel rail. Your job may be smaller: say which fittings are staying, which are changing and whether you have seen a leak. An inspection establishes the preparation your room needs.",
        "nearby": "Burpham, Guildford and nearby areas",
        "related": ("/projects/ensuite-renovation-merrow-guildford", "see the completed Merrow ensuite and photographs"),
    },
    "burpham": {
        "intro": "For a tap, toilet, basin or radiator job in Burpham, describe the fault or planned replacement and send the postcode. You deal with Nigel directly; his base is Guildford, and a visit is arranged after coverage and availability are discussed.",
        "detail": "If several small repairs need attention, list each fitting and photograph them separately. Say which problem is urgent and which items you want replaced. This helps distinguish a single repair from a visit involving several parts, without assuming that a whole bathroom must be changed.",
        "nearby": "Merrow, Guildford and nearby areas",
        "related": ("/toilet-repair-burpham", "Toilet repair information for Burpham"),
    },
    "shalford": {
        "intro": "For Shalford plumbing enquiries, send Nigel the postcode and explain what you need: an active leak, a fitting repair or planned pipework. He is based in Guildford and will discuss the job and travel before any booking is agreed.",
        "detail": "If the problem appeared after a fitting was changed, mention what was installed and whether water escapes during filling or draining. For planned work, send the product details before ordering so connections, access and any pipework changes can be considered.",
        "nearby": "Guildford, Godalming and surrounding areas",
        "related": ("/leak-repair-shalford", "Discussing a leak repair in Shalford"),
    },
    "woking": {
        "intro": "For general plumbing, replacement taps or radiators, pipework and bathroom fitting in Woking, describe the job and send your postcode. You deal directly with Nigel, based in Guildford, who can confirm coverage and the next step before a visit is arranged.",
        "detail": "Say which fitting is affected, when the problem occurs and whether water is still escaping. For planned work, explain which fittings are changing and whether the layout stays the same. Share photographs of safely visible areas if useful; do not remove fittings to take them.",
        "nearby": "Guildford, Godalming and nearby Surrey areas",
        "related": ("/leak-repair-woking", "Leak repair in Woking"),
    },
    "aldershot": {
        "intro": "For a leaking pipe, running toilet or planned bathroom plumbing in Aldershot, send Nigel a short description and the job postcode. He is based in Guildford and can confirm coverage and the next step before you arrange work.",
        "detail": "Tell Nigel which fixture is affected, whether water is still escaping and whether you can safely isolate it. Photos can help with a tap, toilet or visible pipework problem; use WhatsApp after making contact if you have them.",
        "nearby": "Camberley, Farnborough and surrounding areas",
        "related": ("/leak-repair-aldershot", "Leak repair in Aldershot"),
    },
    "camberley": {
        "intro": "Need help with a leak, toilet or bathroom fitting in Camberley? Describe what you can see and send the postcode so Guildford-based Nigel can discuss the work and confirm whether he can attend your address.",
        "detail": "For a leak, note whether it is at a pipe, tap, toilet or waste, whether it happens continuously and whether you can safely turn off the water. Call for an active leak rather than waiting for an online reply.",
        "nearby": "Aldershot, Farnborough and nearby Surrey areas",
        "related": ("/leak-repair-camberley", "Leak repair in Camberley"),
    },
    "epsom": {
        "intro": "For a leaking tap, toilet fault or planned bathroom plumbing in Epsom, tell me what you have noticed and whether the water can be isolated. I am based in Guildford; sending the postcode helps me confirm travel and the next step.",
        "detail": "Epsom enquiries can range from a small repair to bathroom pipework. If you can, describe the fixture, when the problem started and whether access or parking needs arranging. For an active leak, call rather than waiting for a form reply.",
        "nearby": "Leatherhead and other nearby Surrey areas",
    },
    "leatherhead": {
        "intro": "Need help with a radiator valve, leaking pipe or bathroom fitting in Leatherhead? Send a description and postcode so I can understand the work and confirm whether the location fits my route from Guildford.",
        "detail": "For radiator or pipework enquiries, say whether the issue is with one room or several and whether water is escaping. For planned bathrooms, tell me which fittings you want to change. Photos can be shared through WhatsApp after making contact.",
        "nearby": "Epsom and surrounding Surrey towns",
        "related": ("/leak-repair-leatherhead", "Leak repairs in Leatherhead"),
    },
    "fairlands": {
        "intro": "For toilet faults, leaking fittings or a planned bathroom update in Fairlands, send Nigel the job postcode and a short description of what happens. He is based in Guildford and will confirm travel and availability before agreeing a visit.",
        "detail": "For a toilet problem, say whether it has a push button or lever, whether the cistern is concealed, and whether the water runs into the pan or leaks outside. A photograph of the accessible toilet and the water-inlet connection can help discuss the likely work; do not remove the cistern or boxing just to take a picture.",
        "nearby": "Guildford, Worplesdon and nearby Surrey areas",
        "related": ("/toilet-repair-fairlands", "Toilet repairs in Fairlands"),
    },
    "godalming": {
        "intro": "For a running toilet, dripping fitting or planned bathroom plumbing in Godalming, describe the problem and send the job postcode. Nigel is based in Guildford and will confirm travel and availability before arranging any work.",
        "detail": "For a toilet that will not flush or keeps refilling, say whether it has a push button or handle, and whether the cistern is concealed. A photo of the outside and a short description can help identify the type of parts and access needed; do not dismantle the toilet to take photographs.",
        "nearby": "Guildford and nearby Surrey towns",
        "related": ("/toilet-repair-godalming", "Toilet repairs in Godalming"),
    },
    "farnborough": {
        "intro": "For domestic plumbing work in Farnborough, from taps and toilets to showers and radiator pipework, describe the job and send your postcode. I am based in Guildford and can confirm whether I can take on the work in your part of Farnborough.",
        "detail": "Farnborough is in Hampshire, close to the Surrey service area. The postcode and a short description help me check travel and discuss any charge before arranging work. Call for an urgent plumbing issue rather than waiting for an online reply.",
        "nearby": "Aldershot, Camberley and nearby areas",
    },
}


def add_batch8_context(html: str, path: str) -> str:
    """A small, reviewed set of contextual sections; never link private drafts."""
    if path not in {"/", "/plumber-guildford", "/plumber-woking", "/leak-repair-farnham"}:
        return html
    from business import plumbing_advice, real_projects

    project_path = "/projects/ensuite-renovation-merrow-guildford"
    advice_path = "/advice/shower-replacement-waterproofing-rebuild"
    published = {p.path for p in real_projects.visible_projects()}
    published.update(a.path for a in plumbing_advice.visible_articles())
    proof = []
    if project_path in published:
        proof.append('<a href="' + project_path + '">the completed Merrow ensuite project</a>')
    if advice_path in published:
        proof.append('<a href="' + advice_path + '">the shower replacement and waterproofing guide</a>')
    proof_html = ('<p>For a real example of preparation and finished work, see ' +
                  ' and '.join(proof) + '. The project took place in Merrow, Guildford.</p>') if proof else ''
    if path == "/":
        if not proof:
            return html
        section = ('<section class="section-alt" id="batch8-home-context"><div class="wrap"><div class="intro">'
                   '<h2>Planning a shower or bathroom job?</h2>'
                   '<p>Understanding the preparation can help you explain the work you need. '
                   '<a href="/bathroom-plumbing-guildford">Bathroom and shower plumbing</a> '
                   'covers the service enquiries Nigel can discuss.</p>' + proof_html +
                   '<p><a href="/request-quote">Send your job details and postcode</a> '
                   'to discuss whether a visit is needed.</p></div></div></section>')
        return html.replace('<section id="reviews">', section + '<section id="reviews">', 1)
    if path == "/plumber-guildford":
        heading = "Choosing the next step for your Guildford plumbing job"
        paragraphs = (
            '<p>For a repair, say which fitting is affected, when the problem occurs and whether '
            'water is still escaping. A leaking waste, a running toilet and a faulty valve can '
            'need different work; the symptoms alone do not establish which part should be replaced.</p>'
            '<p>For planned <a href="/bathroom-plumbing-guildford">bathroom plumbing in Guildford</a>, '
            'explain which fittings are changing, whether the layout stays the same and what access '
            'is available. Hidden pipework or damaged supporting construction may need inspection '
            'before the scope and quotation can be confirmed.</p>' +
            '<p>Send the postcode, a short description and photographs of safely visible areas '
            'through <a href="/request-quote">the enquiry form</a> or WhatsApp. '
            'Call for an active leak rather than waiting for an online reply; attendance depends '
            'on the problem, location and availability.</p>')
        marker = '<section class="section-dark" id="about">'
    elif path == "/plumber-woking":
        heading = "Planning a repair or bathroom visit in Woking"
        paragraphs = (
            '<p>For <a href="/bathroom-plumbing-woking">bathroom plumbing in Woking</a>, '
            'tell Nigel whether you need a small fitting replacement or wider pipework and preparation. '
            'Tray and enclosure dimensions, the existing supply and waste arrangement, and access '
            'to connections can affect the work. Do not order replacement fittings on appearance alone.</p>'
            + proof_html +
            '<p>For a dripping tap, sink or basin waste, faulty valve, toilet mechanism or pipework repair, '
            'see <a href="/general-plumbing-surrey">general plumbing and small repairs</a>. '
            'For visible supply or waste leaks, see <a href="/leak-repair-woking">leak repairs in Woking</a>. '
            'Planned shower, basin and sanitaryware work is covered by the Woking bathroom link above. '
            '<a href="/request-quote">Send the Woking postcode and job details</a> to confirm coverage '
            'and the next step. No visit or immediate attendance is confirmed by submitting the form.</p>')
        marker = '<section id="about">'
    else:
        heading = "An active leak or an occasional drip?"
        paragraphs = (
            '<p>If water is escaping continuously, call Nigel and explain whether you can safely '
            'isolate it. Keep clear of wet electrical equipment and obtain appropriate emergency '
            'help if water may be reaching electrics. Do not dismantle fittings or open a ceiling '
            'to investigate or take photographs.</p>'
            '<p>For an intermittent leak, note whether it appears when a tap, shower or appliance '
            'is used, or while everything is off. Water can travel before becoming visible, so '
            'the damp patch alone does not identify the faulty pipe or fitting. Accessible connections '
            'and waste joints may need checking before a repair is agreed.</p>'
            '<p>A repair enquiry is not automatically a recommendation to replace a bathroom. '
            'If a shower is involved, the <a href="/bathroom-plumbing-farnham">Farnham bathroom plumbing page</a> '
            'explains the wider service scope. '
            '<a href="/request-quote">Send the Farnham postcode and a short description</a> for a planned '
            'repair, or call for an active leak. Nigel is based in Guildford and will confirm coverage '
            'and availability.</p>')
        marker = '<div class="wrap section"><h2>Other Plumbing Services in Farnham</h2>'
    section = ('<section class="section-pale"><div class="wrap section"><h2>' +
               heading + '</h2>' + paragraphs + '</div></section>')
    if path == "/plumber-guildford" and project_path in published:
        # Surface approved, published Merrow evidence before the service list.
        # The project/advice links disappear automatically if no longer public.
        real_work = ('<section class="section-pale" id="guildford-real-work">'
                     '<div class="wrap section"><h2>Completed plumbing work near Guildford</h2>'
                     + proof_html +
                     '<p>If water is escaping from a pipe, tap or waste connection, see <a href="/leak-repair-guildford">leak and pipe repairs in Guildford</a>. '
                     'For running cisterns, flushing faults and leaking toilet connections, see <a href="/toilet-repair-guildford">toilet repairs in Guildford</a>. '
                     '<a href="/request-quote">Send your postcode and job details</a> to discuss the next step.</p>'
                     '<p>For shower pipework, sanitaryware changes and planned fitting work, read about <a href="/bathroom-plumbing-guildford">bathroom plumbing in Guildford</a>. For an active urgent plumbing problem, <a href="/emergency-plumber-guildford">read the urgent plumbing guidance</a> and call to discuss availability.</p>'
                     '</div></section>')
        html = html.replace('<section id="services">', real_work + '<section id="services">', 1)
    return html.replace(marker, section + marker, 1)


def get_company_logo_html(logo_value: str) -> str:
    return f'<img src="{logo_value}" alt="Nigel Harvey Ltd logo" class="logo" width="240" height="90">' if logo_value else ''


def render_location_page(location_name: str, logo_html: str, request: Request | None = None, *, absolute_url, _google_reviews_html) -> str:
    london = next((item for item in SOUTH_WEST_LONDON_PAGES if item["name"] == location_name), None)
    if london:
        return render_south_west_london_page(london, request, absolute_url=absolute_url)
    related = ''.join(
        f'<a href="/plumber-{escape(item["slug"])}">Plumber in {escape(item["name"])}</a>'
        for item in LOCATION_PAGES if item['name'] != location_name and overview_active(item['slug'])
    )
    slug = location_name.lower()
    coverage_label = "Hampshire enquiries" if slug == "farnborough" else ("Guildford coverage" if overview_active(slug) else "Surrey coverage")
    canonical = absolute_url(f"/plumber-{slug}", request)
    is_guildford = slug == "guildford"
    primary_note = PRIMARY_LOCATION_NOTES.get(slug)
    if primary_note and slug == "merrow":
        from business import real_projects
        if not any(p.path == primary_note["related"][0] for p in real_projects.visible_projects()):
            primary_note = None
    primary_details_html = (
        f'<section class="section-pale"><div class="wrap"><div class="intro left"><h2>Planning plumbing work in {escape(location_name)}</h2>'
        f'<p>{escape(primary_note["intro"])}</p></div><div class="cards"><div class="card"><h3>Useful details to share</h3>'
        f'<p>{escape(primary_note["detail"])}</p></div><div class="card"><h3>Nearby enquiries</h3>'
        f'<p>I can also discuss work around {escape(primary_note["nearby"])}. Please send the job postcode so I can confirm the area.</p></div>'
        '<div class="card"><h3>How to get started</h3><p>Send the problem, postcode and preferred way to be contacted. '
        'I can then discuss the next step and any relevant charges.</p><p><a href="/request-quote">Request a quote</a></p></div>'
        '</div></div></section>'
    ) if primary_note else ""
    if primary_note and primary_note.get("related"):
        href, label = primary_note["related"]
        if href.startswith("/projects/"):
            primary_details_html += (f'<section><div class="wrap"><p>For a documented local example, '
                                     f'<a href="{escape(href, quote=True)}">{escape(label)}</a>.</p></div></section>')
        else:
            primary_details_html += (f'<section><div class="wrap"><p>Looking for a specific repair? '
                                     f'<a href="{escape(href, quote=True)}">{escape(label)}</a> explains what details to send.</p></div></section>')
    if slug == "merrow" and primary_note:
        # The genuine Merrow ensuite remains separately linked as completed work.
        # These service links do not claim that repairs took place on that project.
        primary_details_html += (
            '<section class="section-pale" id="merrow-plumbing-options"><div class="wrap section">'
            '<h2>Repairs and planned plumbing work in Merrow</h2>'
            '<p>For taps, toilets, sinks, wastes and other small jobs, see '
            '<a href="/general-plumbing-surrey">general plumbing and repairs</a>. '
            'For visible water escaping from a fitting or pipe, see '
            '<a href="/leak-repair-merrow">leak repairs in Merrow</a>. '
            'For sanitaryware, showers and planned fitting changes, see '
            '<a href="/bathroom-plumbing-merrow">bathroom plumbing in Merrow</a>; '
            'radiators and valves are also covered under '
            '<a href="/heating-repairs-surrey">heating and radiator plumbing</a>. '
            'Send your postcode and job details via <a href="/request-quote">the enquiry form</a> '
            'to discuss suitability and availability before a visit.</p></div></section>'
        )
    location_intro = primary_note["intro"] if primary_note else (
        f"Reliable domestic plumbing for leaks, taps, toilets, bathrooms, showers, radiators and pipework in {location_name} and surrounding Surrey areas. From first enquiry to finished job, you deal directly with me, Nigel."
    )

    title = (
        "Plumber in Guildford | Nigel Harvey Plumbing"
        if is_guildford else
        f"Plumber in {location_name} | Nigel Harvey Plumbing"
    )
    meta_description = (
        "Guildford plumber for general plumbing, new taps, sinks, radiators, bathroom fitting, pipework and repairs. Contact Nigel directly for a quote."
        if is_guildford else
        f"Plumbing in {location_name} for leaks, taps, toilets, bathrooms and pipework. Send your postcode and job details to Nigel to discuss availability and a quote."
    )
    if slug == "farnborough":
        meta_description = ("Domestic plumbing in Farnborough for taps, toilets, showers, radiators and pipework. "
                            "Contact Guildford-based Nigel with the job details and postcode.")
    elif slug == "aldershot":
        title = "Plumber in Aldershot | Repairs | Nigel Harvey Plumbing"
        meta_description = ("A leaking tap, toilet fault or bathroom plumbing job in Aldershot? "
                            "Tell Guildford-based Nigel what is happening and send your postcode to discuss a quote.")
    elif slug == "camberley":
        title = "Plumber in Camberley | Repairs | Nigel Harvey Plumbing"
        meta_description = ("Need plumbing help in Camberley? Describe a leak, tap, toilet or bathroom job "
                            "and send your postcode to Guildford-based Nigel for the next step.")
    elif slug == "woking":
        title = "Plumber in Woking | Nigel Harvey Plumbing"
        meta_description = ("Plumber in Woking for general plumbing, kitchen taps, radiators, bathroom fitting and repairs. "
                            "Contact Guildford-based Nigel with your postcode and job details.")

    breadcrumb_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": absolute_url("/", request)},
            {"@type": "ListItem", "position": 2, "name": f"Plumber in {location_name}", "item": canonical},
        ],
    }, ensure_ascii=False)
    local_schema = build_homepage_business_schema(absolute_url("/", request))


    if is_guildford:
        faq_items = [
            ("What plumbing work do you cover in Guildford?", "Nigel Harvey Plumbing covers domestic plumbing including leaks, taps, toilets, sinks, wastes, radiators and valves, bathroom plumbing, pipework changes and other general plumbing repairs."),
            ("Can I request a plumbing quote online?", "Yes. Send the job details through the online quote form. You can share photos separately via WhatsApp if useful, and Nigel can review what is required before arranging the next step."),
            ("Do you cover areas around Guildford as well?", "Yes. The business is based in Guildford and also covers nearby Surrey areas including Godalming, Woking, Farnham, Fairlands, Worplesdon, Merrow, Burpham and Shalford."),
            ("Do you undertake small plumbing jobs?", "Yes. Enquiries about dripping taps, toilet mechanisms, leaking wastes and other small domestic repairs are welcome. Send the details to discuss availability."),
            ("Can you supply and install replacement fittings?", "We can discuss suitable fittings and whether you would prefer to supply them yourself. Compatibility with the existing installation should be checked before ordering."),
            ("Can you investigate low water pressure?", "Yes. Tell me whether the issue affects hot water, cold water, one outlet or several outlets. The cause may need investigation before a repair can be recommended."),
            ("What should I do if I discover a water leak?", "If safe, isolate the affected water supply or close the internal stop tap. Keep away from wet electrical fittings and call for urgent plumbing assistance if water is still escaping."),
            ("Do you carry out plumbing work for landlords?", "Yes, domestic plumbing enquiries from landlords are welcome. Please provide the property postcode, job details and access arrangements so we can discuss the work."),
        ]
        faq_schema = json.dumps({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faq_items
            ],
        }, ensure_ascii=False)
        faq_html = ''.join(
            f'<div class="card faq"><h3>{escape(q)}</h3><p>{escape(a)}</p></div>'
            for q, a in faq_items
        )
        local_service_links = ''.join([
            '<a href="/leak-repair-guildford">Leak Repair in Guildford</a>',
            '<a href="/toilet-repair-guildford">Toilet Repairs in Guildford</a>',
            '<a href="/bathroom-plumbing-guildford">Bathroom Plumbing in Guildford</a>',
            '<a href="/emergency-plumber-guildford">Urgent Plumbing in Guildford</a>',
        ])
        reviews_html = _google_reviews_html()
        return render_shared_public_page(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(meta_description)}"><meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{escape(canonical)}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(meta_description)}"><meta property="og:url" content="{escape(canonical)}">
<script type="application/ld+json">{breadcrumb_schema}</script><script type="application/ld+json">{local_schema}</script><script type="application/ld+json">{faq_schema}</script></head><body>
<div class="topbar"><div class="wrap"><span>Local plumber serving Guildford &amp; Surrey</span><span>Call Nigel: {escape(COMPANY_PHONE)} &nbsp; · &nbsp; {escape(COMPANY_EMAIL)}</span></div></div>
<header class="site-header"><div class="wrap site-nav"><div class="brand">Nigel Harvey <small>PLUMBING</small></div><div class="navlinks"><a href="#services">Services</a><a href="#about">About</a><a href="#reviews">Reviews</a><a href="#areas">Areas</a><a class="btn" href="/request-quote">Get a Quote</a></div></div></header>
<section class="guildford-hero"><div class="wrap"><div class="hero-copy"><div class="eyebrow">Nigel Harvey Plumbing · Guildford</div><h1>Plumber in Guildford</h1><p>Guildford plumbing repairs for leaking taps, running toilets, wastes and pipework, alongside planned bathroom installations and radiator replacements. I provide domestic plumbing services throughout Guildford and nearby areas. Whether you have a leaking pipe, a faulty toilet or are planning improvements to your home, you deal directly with me, Nigel. I’ll discuss the work and availability before any visit.</p><div class="actions"><a class="btn" href="/request-quote">Get a Quote</a><a class="btn white" href="tel:{escape(COMPANY_PHONE_TEL)}">Call {escape(COMPANY_PHONE)}</a></div></div></div></section>
<div class="trust"><div class="wrap trustgrid"><div><strong>Local &amp; independent</strong><span>Based in Guildford</span></div><div><strong>Clear communication</strong><span>Deal directly with Nigel</span></div><div><strong>Clear quotes</strong><span>Work &amp; charges explained</span></div><div><strong>Guildford coverage</strong><span>Guildford &amp; nearby areas</span></div></div></div>
<section id="services"><div class="wrap"><div class="intro"><h2>Plumbing services in Guildford</h2><p>Whether you have a leaking fitting, a toilet that is not working properly, a radiator or valve problem, or planned bathroom plumbing, send the details directly to Nigel. Photos and a short description can help establish what may be required before the visit.</p></div><div class="service-links">{local_service_links}</div></div></section>
<section class="section-pale"><div class="wrap"><div class="intro"><h2>Domestic plumbing work I can help with</h2><p>Practical plumbing repairs and planned work for homes and landlords across Guildford.</p></div><div class="cards"><div class="card"><h3>Leaks, taps &amp; toilets</h3><p>Repairs to leaking pipework and fittings, taps, toilet mechanisms, wastes, traps and other everyday plumbing problems.</p></div><div class="card"><h3>Bathrooms &amp; showers</h3><p>Bathroom plumbing, sanitaryware connections, shower pipework, first and second fix work and practical plumbing alterations.</p></div><div class="card"><h3>Radiators &amp; pipework</h3><p>Radiators, TRVs and valves, towel radiators, pipework alterations and plumbing-related heating work.</p></div></div></div></section>
<section><div class="wrap"><div class="intro"><h2>Common Guildford plumbing enquiries</h2><p>Small repairs matter too. If a tap keeps dripping, a toilet runs after flushing, a waste leaks under the sink or a radiator valve needs attention, tell me what you can see and whether the water can be safely isolated.</p><p>For a plumbing enquiry, send your Guildford postcode and describe whether you need a repair, a replacement fitting or planned pipework. Note the affected tap, sink, toilet, radiator, shower or other fixture, and include photographs of safely accessible areas if useful. You can discuss the scope before agreeing a visit.</p><p>For a specific problem, read about <a href="/leak-repair-guildford">leak repairs</a> or <a href="/toilet-repair-guildford">toilet repairs in Guildford</a>. For a wider mix of minor jobs, see <a href="/general-plumbing-surrey">general plumbing in Guildford</a>. For an urgent issue, see the <a href="/emergency-plumber-guildford">emergency plumbing information</a> and call or leave a message. Response times and attendance are subject to availability.</p><p>I am based in Guildford; if you are in <a href="/plumber-merrow">Merrow</a>, <a href="/plumber-burpham">Burpham</a>, Worplesdon or West Horsley, send the postcode with your enquiry.</p></div></div></section>
<section class="section-pale"><div class="wrap"><div class="intro"><h2>Understanding common plumbing problems</h2></div><div class="cards"><div class="card"><h3>Leaking pipes and fittings</h3><p>Even a small leak can damage cupboards, flooring or ceilings. I can investigate visible leaks, damaged pipework and faulty connections to identify the cause before discussing a repair.</p></div><div class="card"><h3>Low water pressure and poor shower flow</h3><p>Restricted pipework, faulty valves, blocked filters or the existing water supply can affect flow. Establishing whether the problem affects one outlet or the whole property helps narrow down the cause before replacing fittings.</p></div><div class="card"><h3>Running toilets and dripping taps</h3><p>A constantly running toilet or dripping tap can waste water. Depending on the condition and design of the fitting, replacing an internal component may be enough without replacing the entire unit.</p></div><div class="card"><h3>Cold radiators and heating circulation</h3><p>Radiators that heat unevenly may have trapped air, circulation problems, faulty valves or accumulated sludge. I can investigate water-side heating issues and discuss suitable repairs.</p></div></div></div></section>
<section><div class="wrap"><div class="intro"><h2>How much does a plumber cost in Guildford?</h2><p>Plumbing costs depend on the type of work, accessibility, materials required and the condition of the existing installation. Replacing an accessible tap or toilet mechanism may be straightforward, while concealed leaks and alterations to pipework can require further investigation.</p><p>Wherever possible, I discuss expected costs before work begins. If investigation reveals additional work, we can discuss the scope and charges before proceeding. Photographs of safely accessible fittings can help me understand the job and provide more accurate guidance.</p></div></div></section>
<section class="section-dark" id="about"><div class="wrap"><div class="intro"><h2>A local Guildford plumber you deal with directly</h2><p>Nigel Harvey Plumbing is based in Guildford. When you enquire, you deal directly with Nigel rather than a call centre or salesperson. The aim is straightforward communication, a clear quotation and a practical plan for getting the work completed.</p></div><div class="cards"><div class="card"><h3>Direct contact</h3><p>Speak directly with the person who will be carrying out the plumbing work.</p></div><div class="card"><h3>Clear quotations</h3><p>Work and relevant charges can be set out before you decide whether to proceed.</p></div><div class="card"><h3>Local coverage</h3><p>Based in Guildford and covering surrounding towns and villages across Surrey.</p></div></div></div></section>
<section class="review-section" id="reviews"><div class="wrap"><div class="intro"><h2>Customer reviews</h2><p>Recent independent Google feedback from plumbing customers.</p></div><div class="reviewbox">{reviews_html}</div></div></section>
<section id="areas"><div class="wrap"><div class="intro"><h2>Areas near Guildford</h2><p>As well as Guildford itself, plumbing work is available across nearby Surrey areas. Use the local pages below for more information.</p></div><div class="area-links">{related}</div></div></section>
<section class="section-pale"><div class="wrap"><div class="intro"><h2>Frequently asked questions</h2></div><div class="faq-grid">{faq_html}</div></div></section>
<section class="cta-blue"><div class="wrap"><div><h2>Need a plumber in Guildford?</h2><p>Send your postcode, a short description and photos if useful, or call Nigel directly.</p></div><div class="actions"><a class="btn white" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Nigel</a><a class="btn white" href="/request-quote">Get a Quote</a></div></div></section>
<footer><div class="wrap foot"><div><strong>Nigel Harvey Plumbing</strong><br>Nigel Harvey Ltd · Guildford, Surrey</div><div>{escape(COMPANY_PHONE)}<br>{escape(COMPANY_EMAIL)}</div></div></footer><a class="mobile-call" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Nigel · {escape(COMPANY_PHONE)}</a></body></html>""")

    faq_items = [
        (f"What plumbing work do you cover in {location_name}?", f"I cover domestic plumbing in {location_name}, including leaks, taps, toilets, sinks, wastes, radiators and valves, bathroom plumbing, pipework changes and other general plumbing repairs."),
        ("Can I request a plumbing quote online?", "Yes. Send me the job details through the online quote form. You can share photos separately via WhatsApp if useful, and I can discuss what is required before arranging the next step."),
        (f"Do you cover areas around {location_name} as well?", f"I am based in Guildford and receive enquiries from {location_name} and nearby areas. Please send a postcode so I can confirm whether I can take on the job."),
    ]
    faq_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in faq_items
        ],
    }, ensure_ascii=False)
    faq_html = ''.join(
        f'<div class="card faq"><h3>{escape(q)}</h3><p>{escape(a)}</p></div>'
        for q, a in faq_items
    )
    local_service_links = ''.join([
        f'<a href="/leak-repair-{escape(slug)}">Leak Repair in {escape(location_name)}</a>',
        f'<a href="/toilet-repair-{escape(slug)}">Toilet Repairs in {escape(location_name)}</a>',
        f'<a href="/bathroom-plumbing-{escape(slug)}">Bathroom Plumbing in {escape(location_name)}</a>',
        f'<a href="/emergency-plumber-{escape(slug)}">Urgent Plumbing in {escape(location_name)}</a>',
    ])
    if slug == "farnborough":
        local_service_links = ''.join(
            f'<a href="/{escape(item["slug"])}">{escape(item["heading"])}</a>'
            for item in SERVICE_PAGES
        )
    reviews_html = _google_reviews_html()
    return render_shared_public_page(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(meta_description)}"><meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{escape(canonical)}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(meta_description)}"><meta property="og:url" content="{escape(canonical)}">
<script type="application/ld+json">{breadcrumb_schema}</script><script type="application/ld+json">{local_schema}</script><script type="application/ld+json">{faq_schema}</script></head><body>
<div class="topbar"><div class="wrap"><span>Local plumber serving {escape(location_name)} &amp; Surrey</span><span>Call Nigel: {escape(COMPANY_PHONE)} &nbsp; · &nbsp; {escape(COMPANY_EMAIL)}</span></div></div>
<header class="site-header"><div class="wrap site-nav"><a class="brand" href="/">Nigel Harvey <small>PLUMBING</small></a><div class="navlinks"><a href="#services">Services</a><a href="#about">About</a><a href="#reviews">Reviews</a><a href="#areas">Areas</a><a class="btn" href="/request-quote">Get a Quote</a></div></div></header>
<section class="guildford-hero"><div class="wrap"><div class="hero-copy"><div class="eyebrow">Nigel Harvey Plumbing · {escape(location_name)}</div><h1>Plumber in {escape(location_name)}</h1><p>{escape(location_intro)}</p><div class="actions"><a class="btn" href="/request-quote">Get a Quote</a><a class="btn white" href="tel:{escape(COMPANY_PHONE_TEL)}">Call {escape(COMPANY_PHONE)}</a></div></div></div></section>
<div class="trust"><div class="wrap trustgrid"><div><strong>Local &amp; independent</strong><span>Based in Guildford</span></div><div><strong>Clear communication</strong><span>Deal directly with me</span></div><div><strong>Clear quotes</strong><span>Work &amp; charges explained</span></div><div><strong>{coverage_label}</strong><span>{escape(location_name)} &amp; nearby areas</span></div></div></div>
<section id="services"><div class="wrap"><div class="intro"><h2>Plumbing services in {escape(location_name)}</h2><p>Whether you have a leaking fitting, a toilet that is not working properly, a radiator or valve problem, or planned bathroom plumbing, send the details directly to me. Photos and a short description can help me establish what may be required before the visit.</p></div><div class="service-links">{local_service_links}</div></div></section>
{primary_details_html}
<section class="section-pale"><div class="wrap"><div class="intro"><h2>Domestic plumbing work I can help with</h2><p>I provide practical domestic plumbing services across {escape(location_name)} and nearby Surrey areas.</p></div><div class="cards"><div class="card"><h3>Leaks, taps &amp; toilets</h3><p>Repairs to leaking pipework and fittings, taps, toilet mechanisms, wastes, traps and other everyday plumbing problems.</p></div><div class="card"><h3>Bathrooms &amp; showers</h3><p>Bathroom plumbing, sanitaryware connections, shower pipework, first and second fix work and practical plumbing alterations.</p></div><div class="card"><h3>Radiators &amp; pipework</h3><p>Radiators, TRVs and valves, towel radiators, pipework alterations and plumbing-related heating work.</p></div></div></div></section>
<section id="about"><div class="wrap"><div class="intro left"><h2>A local plumber you deal with directly</h2><p>When you contact Nigel Harvey Plumbing, you deal directly with me, Nigel — not a call centre or salesperson. I am based in Guildford and cover {escape(location_name)} and surrounding Surrey areas.</p></div><div class="cards"><div class="card"><h3>Direct contact</h3><p>Speak directly with me, the person carrying out the plumbing work.</p></div><div class="card"><h3>Clear quotations</h3><p>I set out the work and relevant charges before you decide whether to proceed.</p></div><div class="card"><h3>Local coverage</h3><p>Based in Guildford and covering {escape(location_name)} and surrounding Surrey towns and villages.</p></div></div></div></section>
<section class="review-section" id="reviews"><div class="wrap"><div class="reviewbox">{reviews_html}</div></div></section>
<section id="areas"><div class="wrap"><div class="intro"><h2>Areas I cover near {escape(location_name)}</h2><p>I also cover nearby areas across Surrey. Use the links below for local service information.</p></div><div class="area-links">{related}</div></div></section>
<section class="section-pale"><div class="wrap"><div class="intro"><h2>Frequently asked questions</h2></div><div class="faq-grid">{faq_html}</div></div></section>
<section class="cta-blue"><div class="wrap"><div><h2>Need a plumber in {escape(location_name)}?</h2><p>Send your postcode, a short description and photos if useful, or call me directly.</p></div><div class="actions"><a class="btn white" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Nigel</a><a class="btn white" href="/request-quote">Get a Quote</a></div></div></section>
<footer><div class="wrap foot"><div><strong>Nigel Harvey Plumbing</strong><br>Nigel Harvey Ltd · Guildford, Surrey</div><div>{escape(COMPANY_PHONE)}<br>{escape(COMPANY_EMAIL)}</div></div></footer><a class="mobile-call" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Nigel · {escape(COMPANY_PHONE)}</a></body></html>""")


def render_service_page(service: dict, logo_html: str, request: Request | None = None, *, absolute_url, review_badge_html: str = '') -> str:
    service_links = ''.join(f'<a href="/{escape(item["slug"])}">{escape(item["title"])}</a>' for item in SERVICE_PAGES if item['slug'] != service['slug'] and item["slug"] not in {"emergency-plumber-surrey", "bathroom-plumbing-surrey"}) + '<a href="/emergency-plumber-guildford">Emergency plumbing in Guildford</a><a href="/bathroom-plumbing-guildford">Bathroom fitting in Guildford</a>'
    location_links = '<a href="/">Plumber in Guildford</a>' if service["slug"] in {"general-plumbing-surrey", "heating-repairs-surrey"} else ''.join(f'<a href="/plumber-{escape(item["slug"])}">Plumber in {escape(item["name"])}</a>' for item in LOCATION_PAGES)
    # The county service hub links to its actual town/service pages, as well as
    # the overview pages. Farnborough has no published local-service matrix.
    local_service_slug = {"emergency-plumber-surrey": "emergency-plumber",
                          "bathroom-plumbing-surrey": "bathroom-plumbing"}.get(service["slug"])
    town_service_links = (
        '<div class="wrap section"><h2>Local service information</h2><div class="pill-links">' + ''.join(
            f'<a href="/{local_service_slug}-{escape(item["slug"])}">{escape(item["name"])}</a>'
            for item in LOCATION_PAGES if item["slug"] != "farnborough") + '</div></div>'
    ) if local_service_slug else ""
    from business import real_projects, plumbing_advice
    published_planning_links = []
    if any(a.path == "/advice/shower-replacement-waterproofing-rebuild" for a in plumbing_advice.visible_articles()):
        published_planning_links.append('<a href="/advice/shower-replacement-waterproofing-rebuild">shower replacement and waterproofing guide</a>')
    if any(p.path == "/projects/ensuite-renovation-merrow-guildford" for p in real_projects.visible_projects()):
        published_planning_links.append('<a href="/projects/ensuite-renovation-merrow-guildford">completed Merrow, Guildford ensuite</a>')
    planning_detail = (
        '<div class="wrap section"><h2>Bathroom fitting, shower installation and refurbishment</h2>'
        '<p>Whether you want a complete bathroom refit or a replacement shower, basin, toilet or bath, '
        'the existing supplies, wastes, waterproofing and condition behind finishes affect the scope. '
        'Nigel can discuss first- and second-fix plumbing, sanitaryware, tiling and preparation; '
        'electrical work requires the appropriate qualified trade. '
        + ('See the ' + ' and '.join(published_planning_links) + ' for further background. ' if published_planning_links else '') +
        'The work needed at your property must be assessed separately.</p>'
        '<p>For specific local enquiries see <a href="/bathroom-plumbing-woking">bathroom fitting in Woking</a>, '
        '<a href="/bathroom-plumbing-leatherhead">bathroom installations in Leatherhead</a> and '
        '<a href="/bathroom-plumbing-godalming">bathroom work in Godalming</a>, '
        'or <a href="/request-quote">send your plans to Nigel</a>.</p></div>'
    ) if service["slug"] == "bathroom-plumbing-surrey" else ""
    page_title = {
        "emergency-plumber-surrey": "Emergency Plumbing in Surrey",
        "general-plumbing-surrey": "General Plumbing in Guildford",
        "heating-repairs-surrey": "Radiator Repairs Guildford",
    }.get(service["slug"], service["title"]) + " | Nigel Harvey Plumbing"
    canonical = absolute_url(f"/{service['slug']}", request)
    breadcrumb_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": absolute_url("/", request)},
            {"@type": "ListItem", "position": 2, "name": service["title"], "item": canonical},
        ],
    }, ensure_ascii=False)
    service_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "Service",
        "name": service["title"],
        "serviceType": service["heading"],
        "provider": {"@id": absolute_url("/", request) + "#business"},
        "areaServed": ["Guildford"] if service["slug"] in {"general-plumbing-surrey", "heating-repairs-surrey"} else [item["name"] for item in LOCATION_PAGES] + ["Surrey"],
        "url": canonical,
        "description": service["meta"],
    }, ensure_ascii=False)
    general_detail = (
        '<div class="wrap section"><h2>General plumbing repairs and fitting work</h2>'
        '<p>Ask about leaking taps, toilets and cistern parts, kitchen and basin wastes, outside taps, '
        'radiator valves, visible pipework leaks, replacement fittings and small pipework alterations. '
        'Bathroom and shower plumbing, plus larger planned work, can also be discussed separately.</p>'
        '<p>Tell Nigel the job postcode, which fittings are involved, whether anything is leaking '
        'and whether the work is urgent or planned. Photographs of safely accessible areas can help '
        'clarify the scope, without taking fittings apart.</p>'
        '<p>See local information for <a href="/plumber-guildford">Guildford</a> and '
        '<a href="/plumber-woking">Woking</a>, or explore '
        '<a href="/bathroom-plumbing-guildford">bathroom and shower plumbing</a> and '
        '<a href="/heating-repairs-surrey">radiator and heating pipework</a>. '
        '<a href="/request-quote">Send your details to request a quote</a>.</p></div>'
    ) if service["slug"] == "general-plumbing-surrey" else ""
    urgent_detail = (
        '<div class="wrap section"><h2>Calling about an urgent plumbing problem</h2>'
        '<p>Call and tell Nigel what is leaking or not working, whether water is still escaping, what you can safely isolate and the job postcode. '
        'Emergency callouts may be available, including overnight. Nigel may not answer immediately; please leave a message. Response times and attendance are subject to availability.</p>'
        '<p>Nigel is based in <a href="/plumber-guildford">Guildford</a> and also receives urgent enquiries from West Horsley, '
        '<a href="/plumber-aldershot">Aldershot</a>, <a href="/plumber-camberley">Camberley</a> and nearby Surrey areas. '
        'For Guildford-specific information, see <a href="/emergency-plumber-guildford">urgent plumbing in Guildford</a>.</p></div>'
    ) if service["slug"] == "emergency-plumber-surrey" else ""
    if urgent_detail and any(a.path == "/advice/how-to-turn-off-water" for a in plumbing_advice.visible_articles()):
        urgent_detail = urgent_detail.replace(
            "</div>",
            '<p><strong>Water leaking and will not stop?</strong> Read the '
            '<a href="/advice/how-to-turn-off-water">illustrated step-by-step guide to turning off your water safely</a> '
            'before help arrives, if it is safe to follow the instructions.</p></div>',
            1,
        )
    return render_shared_public_page(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(page_title)}</title><meta name="description" content="{escape(service['meta'])}"><meta name="keywords" content="{escape(service['keywords'])}"><link rel="canonical" href="{escape(canonical)}"><meta property="og:type" content="website"><meta property="og:title" content="{escape(page_title)}"><meta property="og:description" content="{escape(service['meta'])}"><meta property="og:url" content="{escape(canonical)}"><script type="application/ld+json">{breadcrumb_schema}</script><script type="application/ld+json">{service_schema}</script></head>
<body><div class="top"><div class="wrap nav"><div class="brand">Nigel Harvey Ltd<small>{escape(service['title'])}</small></div><div class="nav-actions"><a class="btn btn-light" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Nigel</a><a class="btn btn-primary" href="/request-quote">Request a Quote</a><a class="btn btn-light" href="/">Home</a></div></div></div>
<main>
<div class="wrap hero"><div class="hero-card"><div>{logo_html}</div><div class="eyebrow">Guildford plumbing service</div><h1>{escape(service['heading'])}</h1><p class="lead">{escape(service['intro'])}</p><div class="hero-review-badge">{review_badge_html}</div><div class="nav-actions"><a class="btn btn-green" href="tel:{escape(COMPANY_PHONE_TEL)}">Call {escape(COMPANY_PHONE)}</a><a class="btn btn-primary" href="/request-quote">Request a Quote</a></div></div></div>
<div class="wrap section"><h2>What to tell Nigel</h2><p>{escape(service['body'])}</p><div class="grid3"><div class="card item"><h3>Where is the job?</h3><p>Send the postcode so Nigel can confirm whether the location is in his service area.</p></div><div class="card item"><h3>What is happening?</h3><p>Describe the fixture or pipework and whether this is a repair or planned installation.</p></div><div class="card item"><h3>How to get in touch</h3><p>Call for a pressing problem or use the quote form for planned work. You deal directly with Nigel.</p></div></div></div>
{general_detail}
{urgent_detail}
{planning_detail}
{town_service_links}
<div class="wrap section"><h2>Areas covered for {escape(service['heading']).lower()}</h2><p>Based in Guildford, I also consider nearby enquiries depending on the job and availability.</p><div class="pill-links">{location_links}</div></div>
<div class="wrap section"><h2>Related plumbing services</h2><div class="pill-links">{service_links}</div></div>
<div class="wrap section"><h2>Frequently asked questions</h2><div class="faq-grid"><div class="card faq"><h3>How do I check whether you cover my address?</h3><p>Send your postcode and a short description. Nigel can confirm the location before arranging any work.</p></div><div class="card faq"><h3>Can I request a quote online?</h3><p>Yes. Send your details through the online quote form. Submission does not confirm a booking.</p></div><div class="card faq"><h3>What if the problem is urgent?</h3><p>Call Nigel to discuss the issue and availability. Isolate an active leak if it is safe to do so.</p></div></div></div>
<div class="wrap"><div class="hero-card cta"><div><h2 style="margin:0 0 8px">Need help with {escape(service['heading']).lower()}?</h2><div style="color:var(--muted)">Call Nigel or send your job details online to discuss the next step.</div></div><div class="nav-actions"><a class="btn btn-green" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Nigel</a><a class="btn btn-primary" href="/request-quote">Request a Quote</a></div></div></div>
<div class="footer"><div class="wrap footer-inner"><div><strong>Nigel Harvey Ltd</strong><br>Plumbing services in Surrey</div><div>{escape(COMPANY_PHONE)}<br>{escape(COMPANY_EMAIL)}<br>Guildford, Surrey and surrounding areas</div></div></div><a href="tel:{escape(COMPANY_PHONE_TEL)}" class="sticky-call">📞 Call Now: {escape(COMPANY_PHONE)}</a></body></html>""")


LOCAL_SERVICE_PAGES = [
    {
        "slug": "emergency-plumber",
        "title": "Emergency Plumber",
        "heading": "Emergency Plumber in {area}",
        "intro": "Have an urgent leak, burst pipe or overflowing toilet in {area}? Call Nigel to describe the problem and discuss availability. If it is safe, isolate the water while you seek help.",
        "service": "emergency plumbing",
        "keywords": "emergency plumber {area}, urgent plumber {area}, plumber {area}",
        "problems": ["Burst pipes", "Leaks", "Overflowing toilets", "Faulty taps", "Urgent pipework repairs"],
    },
    {
        "slug": "toilet-repair",
        "title": "Toilet Repair",
        "heading": "Toilet Repairs in {area}",
        "intro": "Nigel provides toilet repairs in {area}, including leaks, flushing problems, running toilets, faulty cisterns and replacement parts.",
        "service": "toilet repair",
        "keywords": "toilet repair {area}, toilet plumber {area}, plumber {area}",
        "problems": ["Toilets not flushing", "Running toilets", "Leaking toilets", "Faulty cistern parts", "Replacement parts"],
    },
    {
        "slug": "leak-repair",
        "title": "Leak Repair",
        "heading": "Leak Repairs in {area}",
        "intro": "Nigel helps with leak repairs in {area}, from visible pipe leaks and dripping fittings to hidden plumbing leaks that need careful investigation.",
        "service": "leak repair",
        "keywords": "leak repair {area}, leaking pipe {area}, plumber {area}",
        "problems": ["Leaking pipes", "Dripping fittings", "Water damage concerns", "Hidden leaks", "Bathroom and kitchen leaks"],
    },
    {
        "slug": "bathroom-plumbing",
        "title": "Bathroom Plumbing",
        "heading": "Bathroom Plumbing in {area}",
        "intro": "Nigel provides bathroom plumbing in {area}, including pipework changes, toilet fitting, basin plumbing, shower connections and bathroom repair work.",
        "service": "bathroom plumbing",
        "keywords": "bathroom plumbing {area}, bathroom plumber {area}, plumber {area}",
        "problems": ["Toilet fitting", "Basin plumbing", "Shower pipework", "Bath connections", "Bathroom leaks"],
    },
]


def render_local_service_location_page(service: dict, location: dict, logo_html: str, request: Request | None = None, *, absolute_url, review_badge_html: str = '') -> str:
    area = location["name"]
    area_slug = location["slug"]
    service_slug = service["slug"]
    title = service["title"]
    heading = service["heading"].format(area=area)
    intro = service["intro"].format(area=area)
    keywords = service["keywords"].format(area=area)
    canonical = absolute_url(f"/{service_slug}-{area_slug}", request)
    priority_details = {
        ("leak-repair", "aldershot"): (
            "What to do if you have a water leak in Aldershot",
            "If you have noticed water leaking at home, try to see where it is coming from without taking anything apart. Tell me whether the water appears all the time or only when you use a tap, shower or toilet. If water is leaking badly, turn off the water at the stopcock, but only if it is safe. Take a photo or short video if you can do so safely and send it to me on WhatsApp, along with your postcode and a brief description. This can help me understand the problem and discuss what may be needed before visiting."
        ),
        ("leak-repair", "camberley"): (
            "What to do if you have a water leak in Camberley",
            "For a Camberley leak enquiry, tell me whether water is escaping continuously or only when a particular fitting is used. For example, a damp kitchen cupboard when the sink empties may point to a waste connection rather than a pressurised supply. Do not undo pipework to test this. If water is escaping rapidly, turn off the stopcock if safe and keep clear of nearby electrics. Send the postcode, a photo of visible connections and when the water appears so we can discuss the next step."
        ),
        ("leak-repair", "farnham"): (
            "What to do if you have a water leak in Farnham",
            "If you have spotted water around a tap, toilet, sink or shower, tell me where it appears and whether it happens all the time or only when that fitting is used. A drip under a sink when the tap runs can be a different problem from a pipe that leaks continuously. Do not remove panels or take fittings apart just to find the cause. If water is escaping badly, turn it off at the stopcock if safe. Send a photo or short video on WhatsApp, with your Farnham postcode and a description, so I can discuss the likely next step and whether I can attend from Guildford."
        ),
        ("leak-repair", "guildford"): (
            "What to do if you have a water leak in Guildford",
            "If you have noticed water leaking at home, try to see where it is coming from without taking anything apart. Tell me whether the water appears all the time or only when you use a tap, shower or toilet. If water is leaking badly, turn off the water at the stopcock, but only if it is safe. Take a photo or short video if you can do so safely and send it to me on WhatsApp, along with your postcode and a brief description. This can help me understand the problem and discuss what may be needed before visiting."
        ),
        ("leak-repair", "woking"): (
            "What to do if you have a water leak in Woking",
            "If you have noticed water leaking at home, try to see where it is coming from without taking anything apart. Tell me whether the water appears all the time or only when you use a tap, shower or appliance. If water is leaking badly, turn off the water at the stopcock, but only if it is safe. Take a photo or short video if you can do so safely and send it to me on WhatsApp, along with your postcode and a brief description. This can help me understand the problem and discuss what may be needed before visiting."
        ),
        ("leak-repair", "merrow"): (
            "What to do if you have a water leak in Merrow",
            "If you have noticed water leaking at home, try to see where it is coming from without taking anything apart. If the leak is near a shower, tell me whether water appears while the shower is running or afterwards. If water is leaking badly, turn off the water at the stopcock, but only if it is safe. Take a photo or short video if you can do so safely and send it to me on WhatsApp, along with your postcode and a brief description. This can help me understand the problem and discuss what may be needed before visiting."
        ),
        ("leak-repair", "fairlands"): (
            "What to do if you have a water leak in Fairlands",
            "For a leak in Fairlands, let me know whether the dampness is under a basin, behind a toilet or near a shower, and whether it changes when the fitting is used. A stain on a ceiling does not necessarily show exactly where the leak started, so avoid opening surfaces yourself. If there is active water escape, isolate the supply only when safe. A photograph of the affected area and the Fairlands postcode will help me discuss possible checks and availability."
        ),
        ("leak-repair", "leatherhead"): (
            "What to check before reporting a leak in Leatherhead",
            "A damp cupboard beneath a basin or kitchen sink may become wet only while the waste is draining, whereas a leaking supply joint can let water escape even when the tap is off. Tell me when you first see the water, which fitting was being used and whether the leak continues after the water is turned off. A photograph of the visible pipework, waste trap or wet area can help me discuss the likely inspection and parts, but a damp patch does not by itself identify the failed connection. Do not open walls or remove shower panels to investigate. For water escaping rapidly, close the stopcock if safe; keep away from electrical fittings near water. Include your Leatherhead postcode so I can confirm travel and availability."
        ),
        ("toilet-repair", "guildford"): (
            "What to check before a toilet repair in Guildford",
            "A toilet that keeps running into the pan after flushing may have a different fault from one that fills slowly or leaks onto the floor. Tell me which symptom you see, whether the flush is a button or lever, and if the cistern is exposed or concealed behind a panel. The fill valve, flush mechanism, seals and external connections need different checks; I cannot identify the faulty part from the symptom alone. If water is escaping, isolate the toilet supply only if it is safe. Send your Guildford postcode and a photograph of the accessible fitting, without dismantling it, so I can discuss repair or replacement options before a visit."
        ),
        ("bathroom-plumbing", "guildford"): (
            "Planning a bathroom or shower plumbing job in Guildford",
            "For a replacement shower, basin, toilet or bath, tell me which fittings will stay in the same position and which will move. Existing hot and cold supplies, waste fall, access beneath the tray or bath and the condition of surrounding surfaces can affect the scope. A straightforward fitting replacement is different from moving pipework or rebuilding a leaking shower area. Send photographs of safely visible connections and your Guildford postcode; I can discuss the likely work and whether an inspection is needed before quoting."
        ),
        ("bathroom-plumbing", "farnham"): (
            "Replacing bathroom fittings or changing pipework in Farnham",
            "If you are replacing a shower, basin or toilet, say whether the new fitting is the same size and whether the waste and supply positions will change. For a shower tray or enclosure, access to the trap, the waste route and the waterproofing at the tray junction can affect the job. A small replacement may be possible without a full bathroom refurbishment, but hidden damage cannot be ruled out from photos alone. Send the Farnham postcode and pictures of the existing fittings to discuss the next step."
        ),
        ("toilet-repair", "fairlands"): (
            "What to check when a toilet is running or leaking in Fairlands",
            "A toilet that repeatedly refills after it has flushed may be losing water through the flush seal, whereas a fill valve fault may cause the cistern to refill incorrectly or continue admitting water. These are possibilities, not a diagnosis. If the leak appears around the base or supply pipe instead of into the pan, tell me when the water appears and whether it happens even when the toilet has not been used. Describe any push button or lever and whether the cistern is behind boxing or inside a fitted unit; accessible parts and suitable replacement components can differ. A short video of the running water and a photograph of safely visible connections may help before a visit. If water is escaping, isolate the toilet supply only if safe, and send the Fairlands postcode to discuss coverage and availability."
        ),
        ("toilet-repair", "godalming"): (
            "A toilet that keeps running or will not flush in Godalming",
            "If water continues to trickle into the pan after flushing, or the cistern refills repeatedly, note whether the problem stops when the cistern is full. Fill valves, flush mechanisms and seals are among the parts that may need checking; the symptom alone does not confirm which one has failed. Water around the base can have a different source, including a connection or seal. Tell me whether you have a handle, push button or concealed cistern, whether the toilet flushes at all and when any water appears. Send a photograph of safely accessible parts or a short video, plus your Godalming postcode. Do not dismantle concealed boxing or remove the cistern to take photographs. If water is escaping, isolate the supply only if you can do so safely."
        ),
        ("toilet-repair", "woking"): (
            "What details help with a toilet repair in Woking?",
            "If the toilet will not flush, tell me whether the button or handle moves normally, whether the cistern refills, and whether water is running into the pan. For a concealed cistern, a photograph of the flush plate and any existing access panel is more useful than removing boxing. If the leak is outside the toilet, note whether it appears only after flushing or while the toilet is unused. These details can help plan an inspection and suitable parts, not confirm a diagnosis. Send your Woking postcode and photographs of safely accessible areas to discuss availability."
        ),
        ("toilet-repair", "burpham"): (
            "What to do if your toilet is not working in Burpham",
            "Let me know if your toilet will not flush, keeps running, fills slowly or leaks onto the floor. You do not need to take anything apart. If water is escaping, turn off the toilet's water supply only if it is safe. Take a photo or short video of what happens and send it to me on WhatsApp with your postcode and a brief description. This can help me work out what parts might be needed before a visit."
        ),
        ("toilet-repair", "leatherhead"): (
            "What to do if your toilet is not working in Leatherhead",
            "For a toilet repair enquiry in Leatherhead, say whether the cistern fills slowly, runs into the pan after flushing or leaks onto the floor. These symptoms can involve different components, so please do not remove the cistern or concealed boxing to investigate. A photograph of the flush button or lever and any safely accessible isolation valve helps establish what can be checked. If water is escaping, isolate the toilet supply only if safe, and include your Leatherhead postcode when you contact me."
        ),
    }
    # Service-specific guidance for remaining town pages. Keep existing reviewed
    # location-specific sections above; do not invent jobs or local premises.
    service_guidance = {
        "emergency-plumber": (
            f"What to do if you need urgent plumbing help in {area}",
            "If a pipe has burst or water is overflowing, turn off the water at the stopcock if it is safe. Keep away from electrical fittings near water. Tell me what is leaking and whether the water is still running. You can send a photo or short video on WhatsApp if it is safe to take one. Include your postcode. Emergency visits are subject to availability and are not confirmed until agreed."
        ),
        "toilet-repair": (
            f"What to do if your toilet is not working in {area}",
            "Tell me if your toilet will not flush, keeps running, fills slowly or leaks onto the floor. You do not need to take anything apart. If water is escaping, turn off the toilet's water supply only if it is safe. Send a photo or short video on WhatsApp, along with your postcode and a short description. This can help me discuss the likely repair before a visit."
        ),
        "leak-repair": (
            f"What to do if you have a water leak in {area}",
            "Try to see where the water is coming from without taking anything apart. Does it leak all the time or only when you use a tap, toilet or shower? If water is escaping badly, turn it off at the stopcock if it is safe. Send a photo or short video on WhatsApp with your postcode and a short description so I can discuss the next step."
        ),
        "bathroom-plumbing": (
            f"Planning bathroom plumbing work in {area}?",
            "Tell me whether you are replacing a bath, shower, basin or toilet, or changing where the pipes run. A few photos or a short video of the existing bathroom can help me understand the space. Send them on WhatsApp with your postcode and a brief description of what you would like done. Please do not remove any fittings just to take pictures."
        ),
    }
    detail = LOCAL_GUIDANCE.get((service_slug, area_slug),
                               priority_details.get((service_slug, area_slug), service_guidance.get(service_slug)))
    from business.website_contact import whatsapp_url
    whatsapp_message = f"Hello Nigel, I need help with {service['service']} in {area}. My postcode is: . I can send a photo or short video of the problem."
    whatsapp_link = whatsapp_url(COMPANY_PHONE, whatsapp_message)
    whatsapp_html = (f'<p><a class="btn btn-green" href="{escape(whatsapp_link, quote=True)}" target="_blank" rel="noopener noreferrer">Send photos or video on WhatsApp</a></p>' if detail else "")
    from business import plumbing_advice
    # Relevant published guidance, not a claim that a Farnham project was completed.
    farnham_advice_html = (
        '<p>If the leak seems to be around a shower, you can also read '
        '<a href="/advice/shower-replacement-waterproofing-rebuild">what happens during a shower replacement and waterproofing rebuild</a>. '
        'This explains possible repair work; a site visit may still be needed to identify the cause.</p>'
        if ((service_slug, area_slug) in {("leak-repair", "farnham"), ("leak-repair", "leatherhead")}
            and any(article.path == "/advice/shower-replacement-waterproofing-rebuild"
                    for article in plumbing_advice.visible_articles())) else ""
    )
    water_isolation_link_html = (
        '<p><strong>Water leaking and not sure how to isolate it?</strong> '
        'Read the <a href="/advice/how-to-turn-off-water">illustrated emergency water shut-off guide</a> '
        'to recognise common stop taps and isolation valves. Only operate them if it is safe to do so.</p>'
        if (service_slug == "emergency-plumber" or (service_slug, area_slug) == ("leak-repair", "guildford"))
        and any(a.path == "/advice/how-to-turn-off-water" for a in plumbing_advice.visible_articles())
        else ""
    )
    # Helpful, genuinely service-specific follow-up guidance. These are not
    # claims about completed jobs in the named towns; do not fabricate local proof.
    focused_local_links = {
        ("leak-repair", "leatherhead"): (
            '<h3>Is the leak on the supply or waste side?</h3>'
            '<p>If the cupboard is dry until you empty a basin or sink, note whether water appears '
            'around the trap or waste outlet. If water escapes even when nothing is draining, '
            'tell me whether the supply isolation valves are accessible. These observations help '
            'plan an inspection; they do not establish the cause without checking the fittings. '
            'For other plumbing needs, see <a href="/plumber-leatherhead">plumbing coverage in Leatherhead</a>.</p>'
        ),
        ("toilet-repair", "godalming"): (
            '<h3>Repairing a cistern or replacing a toilet?</h3>'
            '<p>A running cistern or weak flush does not automatically mean a new toilet is needed. '
            'Tell me whether the flush is push-button, lever-operated or behind a wall plate, '
            'and whether there is a removable access panel. I can discuss whether a mechanism '
            'repair or a replacement fitting is more appropriate once access and parts are checked. '
            'For other fixtures, see <a href="/plumber-godalming">general plumbing enquiries in Godalming</a>.</p>'
        ),
        ("toilet-repair", "fairlands"): (
            '<h3>What if the toilet is leaking outside the pan?</h3>'
            '<p>Water trickling into the pan is different from water collecting around the base '
            'or the inlet connection. Note whether the floor gets wet only after flushing or '
            'while the toilet is unused. If the cistern is concealed, describe the visible flush '
            'plate and any access panel; do not remove boxing to investigate. '
            'See <a href="/plumber-fairlands">plumbing enquiries in Fairlands</a> for other repairs.</p>'
        ),
    }
    focused_links_html = focused_local_links.get((service_slug, area_slug), "")
    if service_slug == "bathroom-plumbing" and area_slug in {"woking", "leatherhead", "godalming"}:
        # Distinct enquiry advice for high-relevance existing pages; no invented local projects.
        fitting_details = {
            "woking": ("If you are comparing a full bathroom renovation with changing individual fittings, "
                       "list what you want removed, what will remain and whether a shower, bath or toilet is moving. "
                       "Nigel can review the plumbing, tiling and preparation before a quote."),
            "leatherhead": ("For a bath-to-shower conversion or replacement shower, include the tray and enclosure sizes, "
                            "existing waste position and any access beneath the floor. These details help establish "
                            "whether a fitting change also requires pipework or waterproofing work."),
            "godalming": ("For a bathroom refit that changes the layout, share a sketch showing the current and proposed "
                           "positions of the basin, toilet, bath and shower. Waste routes and access affect what "
                           "can be moved before work begins."),
        }[area_slug]
        focused_links_html += (
            f"<h3>Bathroom fitting and renovation enquiries in {escape(area)}</h3>"
            f"<p>{escape(fitting_details)}</p>"
            '<p>See <a href="/bathroom-plumbing-guildford">bathroom fitting in Guildford</a> for the broader service, '
            f'<a href="/plumber-{escape(area_slug)}">general plumbing in {escape(area)}</a> for smaller jobs, '
            'or <a href="/request-quote">request a bathroom fitting quote</a>.</p>'
        )
    # Point to published evidence where relevant, without implying a project
    # took place in a town where it did not.
    if (service_slug, area_slug) in {("bathroom-plumbing", "guildford"), ("bathroom-plumbing", "farnham"), ("bathroom-plumbing", "merrow"), ("emergency-plumber", "merrow")}:
        from business import real_projects
        project_path = "/projects/ensuite-renovation-merrow-guildford"
        advice_path = "/advice/shower-replacement-waterproofing-rebuild"
        if any(p.path == project_path for p in real_projects.visible_projects()):
            focused_links_html += (
                '<p>For a real example of a completed shower and bathroom rebuild, see '
                '<a href="' + project_path + '">the Merrow, Guildford ensuite project</a>. '
                'The extent of work on your property will depend on its condition and fittings.</p>'
            ) if area_slug == "farnham" else (
                '<p>See <a href="' + project_path + '">the completed Merrow ensuite project</a> '
                'for a real example of shower and bathroom preparation near Guildford. '
                'Your property may require different work.</p>'
            )
        if any(a.path == advice_path for a in plumbing_advice.visible_articles()):
            focused_links_html += (
                '<p>Read <a href="' + advice_path + '">the shower replacement and waterproofing guide</a> '
                'for further background on shower plumbing and preparation.</p>'
            )
    # Keep all local service pages discoverable through contextual links to the
    # corresponding area overview and two distinct related services.
    related_service_slugs = {
        "emergency-plumber": ("leak-repair", "toilet-repair"),
        "toilet-repair": ("leak-repair", "bathroom-plumbing"),
        "leak-repair": ("emergency-plumber", "bathroom-plumbing"),
        "bathroom-plumbing": ("toilet-repair", "leak-repair"),
    }
    related_service_labels = {
        "emergency-plumber": "urgent plumbing",
        "toilet-repair": "toilet repairs",
        "leak-repair": "leak repairs",
        "bathroom-plumbing": "bathroom plumbing",
    }
    related_links = [
        f'<a href="/{escape(slug)}-{escape(area_slug)}">{escape(related_service_labels[slug])} in {escape(area)}</a>'
        for slug in related_service_slugs[service_slug]
    ]
    local_navigation_html = (
        f'<p>Other help in {escape(area)}: '
        f'<a href="/plumber-{escape(area_slug)}">general plumbing</a>, '
        f'{related_links[0]} and {related_links[1]}.</p>'
    )
    priority_html = (f'<div class="wrap section"><h2>{escape(detail[0])}</h2><p>{escape(detail[1])}</p>'
                     f'{water_isolation_link_html}{whatsapp_html}{farnham_advice_html}{focused_links_html}{local_navigation_html}<p>For other domestic plumbing jobs, see <a href="/general-plumbing-surrey">general plumbing in Guildford</a> '
                     'or <a href="/request-quote">send the job details</a>.</p></div>') if detail else ""
    if service_slug == "bathroom-plumbing" and area_slug in {"woking", "leatherhead", "godalming"}:
        # Improve existing, relevant bathroom pages rather than creating overlapping town URLs.
        heading = f"Bathroom Fitting & Installation in {area}"
        intro = (f"Planning a bathroom renovation, new shower or replacement fittings in {area}? "
                 "Nigel can discuss bathroom fitting, sanitaryware, pipework alterations and tiling "
                 "from his Guildford base. Send your postcode and project details to confirm coverage.")
    priority_meta = {
        ("bathroom-plumbing", "woking"): "Bathroom fitting and installation in Woking, including shower replacement, sanitaryware, tiling and plumbing for renovations. Ask Nigel about a quote.",
        ("bathroom-plumbing", "leatherhead"): "Bathroom installation and refurbishment in Leatherhead, from showers and sanitaryware to pipework and tiling. Discuss your plans with Nigel.",
        ("bathroom-plumbing", "godalming"): "Bathroom fitting and renovation in Godalming, including showers, sanitaryware and pipework changes. Contact Guildford-based Nigel for a quote.",
        ("leak-repair", "aldershot"): "Leaking pipe or fitting in Aldershot? Tell Guildford-based Nigel where the water appears, whether it can be isolated and your postcode to discuss repair help.",
        ("leak-repair", "camberley"): "Leak repair in Camberley for pipes, taps, toilets and wastes. Tell Guildford-based Nigel where water appears, whether it can be isolated and your postcode.",
        ("leak-repair", "farnham"): "A leaking pipe, tap or bathroom fitting in Farnham? Describe where the water appears and send your postcode to Guildford-based Nigel to discuss the repair.",
        ("toilet-repair", "leatherhead"): "Toilet not flushing, running or leaking in Leatherhead? Tell Nigel what happens, whether water can be isolated and your postcode to discuss a repair.",
    }
    concise_meta = {
        "emergency-plumber": "Urgent plumbing in {area}, subject to availability. Call or leave a message with the postcode and problem. Isolate escaping water if safe.",
        "toilet-repair": "Toilet repair in {area} for running cisterns, weak flushes and leaks. Describe the fault and send your postcode to Nigel to discuss a repair.",
        "leak-repair": "Leak repair in {area} for pipes, taps, toilets and wastes. Send Nigel the postcode and where water appears. Isolate the supply if safe.",
        "bathroom-plumbing": "Bathroom plumbing in {area}: showers, sanitaryware connections and pipework changes. Send Nigel your postcode and plans to discuss a quote.",
    }
    meta_description = priority_meta.get((service_slug, area_slug), concise_meta[service_slug].format(area=area))
    page_title = {
        ("bathroom-plumbing", "woking"): "Bathroom Fitting & Installation Woking | Nigel Harvey",
        ("bathroom-plumbing", "leatherhead"): "Bathroom Installation Leatherhead | Nigel Harvey Plumbing",
        ("bathroom-plumbing", "godalming"): "Bathroom Fitter Godalming | Nigel Harvey Plumbing",
        ("leak-repair", "camberley"): "Leak Repair Camberley | Pipes | Nigel Harvey Plumbing",
        ("leak-repair", "aldershot"): "Leak Repair Aldershot | Pipes | Nigel Harvey Plumbing",
        ("toilet-repair", "leatherhead"): "Toilet Repair Leatherhead | Nigel Harvey Plumbing",
    }.get((service_slug, area_slug), f"{title} in {area} | Nigel Harvey Plumbing")
    if area_slug == "guildford" and service_slug == "emergency-plumber":
        page_title = "Emergency Plumber Guildford | Nigel Harvey Plumbing"
        heading = "Emergency Plumber in Guildford"
        priority_html += (
            '<div class="wrap section"><h2>Emergency and out-of-hours plumbing</h2>'
            '<p>For a time-sensitive leak or burst pipe, call Nigel with your postcode, where water is escaping and what you have safely isolated. '
            'Overnight attendance is not guaranteed. Attendance is subject to availability, and Nigel may not answer immediately. '
            'An online enquiry can provide details, but calling is better for urgent problems.</p></div>'
        )
    if area_slug == "guildford" and service_slug == "bathroom-plumbing":
        page_title = "Bathroom Fitters Guildford | Nigel Harvey Plumbing"
        heading = "Bathroom Fitting & Renovations in Guildford"
        meta_description = "Bathroom fitting and renovations in Guildford, including shower installations, sanitaryware, tiling and pipework. Discuss your plans with Nigel."
        priority_html += (
            '<div class="wrap section"><h2>Full bathroom refits and shower installations</h2>'
            '<p>From replacing individual fittings to a full refurbishment, Nigel can discuss first- and second-fix plumbing, sanitaryware, tiling and preparation. '
            'Existing supplies, waste routes, waterproofing and hidden damage can affect the scope. Electrical work requires the appropriate qualified trade. '
            'Share room dimensions, proposed layout and fitting details before arranging an inspection or quote.</p></div>'
        )
    problem_items = "".join(f"<li>{escape(item)}</li>" for item in service["problems"])
    related_locations = "".join(
        f'<a href="/{escape(service_slug)}-{escape(neighbour)}">{escape(title)} in {escape(LOCAL_SERVICE_AREA_NAMES[neighbour])}</a>'
        for neighbour in LOCAL_SERVICE_NEARBY_AREAS[area_slug] if service_active(neighbour)
    )
    related_services = "".join(
        f'<a href="/{escape(item["slug"])}-{escape(area_slug)}">{escape(item["title"])} in {escape(area)}</a>'
        for item in LOCAL_SERVICE_PAGES if item["slug"] != service_slug
    )
    breadcrumb_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": absolute_url("/", request)},
            {"@type": "ListItem", "position": 2, "name": f"{title} in {area}", "item": canonical},
        ],
    }, ensure_ascii=False)
    service_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "Service",
        "name": f"{title} in {area}",
        "provider": {"@id": absolute_url("/", request) + "#business"},
        "areaServed": [area, "Surrey"],
        "serviceType": service["service"],
        "url": canonical,
        "description": intro,
    }, ensure_ascii=False)

    # This page uses the shared Plumbing header without a second hero logo.
    hero_logo_html = "" if (service_slug, area_slug) == ("leak-repair", "farnham") else f"<div>{logo_html}</div>"

    return render_shared_public_page(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(page_title)}</title>
<meta name="description" content="{escape(meta_description)}">
<meta name="keywords" content="{escape(keywords)}">
<link rel="canonical" href="{escape(canonical)}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(page_title)}"><meta property="og:description" content="{escape(meta_description)}"><meta property="og:url" content="{escape(canonical)}">
<script type="application/ld+json">{breadcrumb_schema}</script>
<script type="application/ld+json">{service_schema}</script>
</head>
<body>
<div class="top"><div class="wrap nav"><div class="brand">Nigel Harvey Ltd<small>{escape(title)} in {escape(area)}</small></div><div class="nav-actions"><a class="btn btn-light" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Now</a><a class="btn btn-primary" href="/request-quote">Request a Quote</a><a class="btn btn-light" href="/">Home</a></div></div></div>
<main>
<div class="wrap hero"><div class="hero-card">{hero_logo_html}<div class="eyebrow">Local plumbing help in {escape(area)}</div><h1>{escape(heading)}</h1><p class="lead">{escape(intro)}</p><div class="hero-review-badge">{review_badge_html}</div><div class="nav-actions"><a class="btn btn-green" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Now: {escape(COMPANY_PHONE)}</a><a class="btn btn-primary" href="/request-quote">Request a Quote</a></div></div></div>

<div class="wrap section"><h2>{escape(title)} Services in {escape(area)}</h2><p>If you are looking for {escape(service["service"])} in {escape(area)}, Nigel provides practical help for local homes, landlords and small businesses.</p><ul class="list">{problem_items}</ul></div>
{priority_html}

<div class="wrap section"><div class="grid3">
<div class="card item"><h3>Discuss availability</h3><p>Send the postcode for {escape(area)} so Nigel can confirm coverage and discuss urgent or planned plumbing work.</p></div>
<div class="card item"><h3>Clear Communication</h3><p>You get straightforward advice and a clear explanation of the work needed.</p></div>
<div class="card item"><h3>Trusted Local Plumber</h3><p>Nigel Harvey Ltd provides dependable domestic plumbing services across Guildford and Surrey.</p></div>
</div></div>

<div class="wrap section"><h2>Other Plumbing Services in {escape(area)}</h2><div class="pill-links">{related_services}</div></div>
<div class="wrap section"><h2>Other Local Service Areas</h2><div class="pill-links">{related_locations}</div></div>

<div class="wrap cta card"><div><h2>Need {escape(title.lower())} in {escape(area)}?</h2><p style="color:#dce9ee">Call now or send the job details online.</p></div><div class="nav-actions"><a class="btn btn-green" href="tel:{escape(COMPANY_PHONE_TEL)}">Call Now: {escape(COMPANY_PHONE)}</a><a class="btn btn-primary" href="/request-quote">Request a Quote</a></div></div>
</main>
<div class="footer"><div class="wrap footer-inner"><div><strong>Nigel Harvey Ltd</strong><br>Plumbing services in Surrey</div><div>{escape(COMPANY_PHONE)}<br>{escape(COMPANY_EMAIL)}<br>{escape(area)}, Surrey and surrounding areas</div></div></div>
<a href="tel:{escape(COMPANY_PHONE_TEL)}" class="sticky-call">📞 Call Now: {escape(COMPANY_PHONE)}</a>
</body></html>""")


def render_south_west_london_page(location: dict, request: Request | None = None, *, absolute_url) -> str:
    """Guildford-based coverage, never a claimed London office or guaranteed visit."""
    name = location["name"]
    canonical = absolute_url(f"/plumber-{location['slug']}", request)
    title = f"Plumber in {name} | Nigel Harvey Plumbing"
    descriptions = {
        "wimbledon": "Wimbledon plumbing repairs and installations: taps, toilets, showers, radiators and pipework. Small jobs welcome. Guildford-based Nigel regularly visits.",
        "morden": "Morden plumbing repairs and installations: taps, toilets, showers, radiators and pipework. Small jobs welcome. Guildford-based Nigel covers the area.",
        "merton": "Merton plumbing repairs and installations: taps, toilets, showers, radiators and pipework. Small jobs welcome. Guildford-based Nigel covers the area.",
    }
    description = descriptions.get(location["slug"], f"Plumbing in {name}: taps, toilets, leaks, bathrooms and radiators. Guildford-based Nigel confirms coverage and availability before a visit.")
    lead = (
        "Over 20 years of plumbing experience. I’m Nigel, based in Guildford, Surrey, and I regularly travel to Wimbledon for work. "
        "I provide domestic plumbing in Wimbledon, from leaking taps and toilet repairs to showers, radiators, pipework and bathroom installations. "
        "Small repairs are welcome too. Send your postcode and job details to discuss availability and relevant charges."
        if location["slug"] == "wimbledon" else
        (f"Over 20 years of plumbing experience. I’m Nigel, based in Guildford, Surrey. "
         f"I provide domestic plumbing in {name}, including tap and toilet repairs, showers, radiators, pipework and bathroom installations. "
         "Small repairs are welcome too. Send your postcode and job details to discuss availability and relevant charges."
         if location["slug"] in {"morden", "merton"} else
         f"Over 20 years of plumbing experience. I’m Nigel, based in Guildford, Surrey. I consider plumbing jobs in {name}, depending on the location and work involved. Send your postcode and job details so I can confirm coverage, availability and the next step.")
    )
    repair_focus = {
        "wimbledon": (
            "Plumbing repairs & installations in Wimbledon",
            "I regularly travel to Wimbledon for work, although my schedule varies. "
            "For a dripping tap, faulty shower, running toilet or leaking waste, describe what happens and send a photograph of the fitting if useful. "
            "I also discuss replacement fittings and planned installations, with timing agreed before a visit."
        ),
        "morden": (
            "Plumbing repairs & installations in Morden",
            "For a toilet that keeps refilling, a dripping tap or a waste leaking under the sink, "
            "tell me what happens and whether the water can be safely isolated. "
            "I can also discuss shower replacements, radiator valves and planned pipework alterations."
        ),
        "merton": (
            "Plumbing repairs & installations across Merton",
            "Merton includes Wimbledon and Morden. For a leaking tap, toilet fault, shower fitting, waste or radiator valve, "
            "send the postcode, a short description and a photograph if useful. "
            "I also take enquiries about planned replacements and installations; we can agree a practical appointment time."
        ),
    }.get(location["slug"])
    repair_focus_html = (
        '<div class="wrap section" id="small-plumbing-repairs"><h2>' + escape(repair_focus[0]) +
        '</h2><p>' + escape(repair_focus[1]) + '</p></div>'
        if repair_focus else ""
    )
    faqs = [
        (f"Is Nigel based in {name}?", "Nigel is based in Guildford, Surrey. He considers jobs in South West London depending on the location, work involved and availability. There is no London office."),
        (f"Can I book an emergency callout in {name}?", "Emergency and out-of-hours callouts, including overnight, are subject to availability. Nigel may not answer immediately. Call or leave a message with the postcode and problem; attendance is not confirmed until agreed."),
        ("What should I send for a quote?", "Send the postcode, a short description, photographs of safely visible fittings and any access details. Nigel will discuss whether a visit is needed and set out the proposed work and relevant charges before you proceed."),
    ]
    schemas = [
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": absolute_url("/", request)},
            {"@type": "ListItem", "position": 2, "name": f"Plumber in {name}", "item": canonical}]},
        {"@context": "https://schema.org", "@type": "Service", "name": f"Domestic plumbing in {name}",
         "serviceType": "Domestic plumbing", "areaServed": [name, "South West London"],
         "provider": {"@id": absolute_url("/", request) + "#business"}, "url": canonical, "description": description},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
    ]
    schema_html = ''.join('<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + '</script>' for schema in schemas)
    related = ''.join(f'<a href="/plumber-{escape(item["slug"])}">{escape(item["name"])}</a>' for item in SOUTH_WEST_LONDON_PAGES if item != location)
    faq_html = ''.join(f'<div class="faq-item"><h3>{escape(q)}</h3><p>{escape(a)}</p></div>' for q, a in faqs)
    return render_shared_public_page(f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description, quote=True)}"><link rel="canonical" href="{escape(canonical, quote=True)}"><meta property="og:type" content="website"><meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:description" content="{escape(description, quote=True)}"><meta property="og:url" content="{escape(canonical, quote=True)}">{schema_html}<style>{SEO_CSS}</style></head><body>
<div class="wrap hero"><div class="hero-card"><div class="eyebrow">Guildford based · South West London enquiries</div><h1>Plumber in {escape(name)}</h1>
<p class="lead">{escape(lead)}</p>
<div class="nav-actions"><a class="btn btn-green" href="tel:{escape(COMPANY_PHONE_TEL)}">Call {escape(COMPANY_PHONE)}</a><a class="btn btn-primary" href="/request-quote">Request a Quote</a></div></div></div>
<div class="wrap section"><h2>Planning plumbing work in {escape(name)}</h2><p>{escape(location['planning'])}</p><p>A quote enquiry does not confirm a booking. Travel, timing, the proposed work and relevant charges are discussed before you agree to proceed.</p></div>
{repair_focus_html}
<div class="wrap section"><h2>Domestic plumbing enquiries</h2><div class="grid3"><div class="card item"><h3>Taps, toilets and leaks</h3><p>Dripping taps, toilet mechanisms, wastes, traps and visible pipework leaks. Describe the fault and whether water is still escaping.</p></div><div class="card item"><h3>Bathrooms and showers</h3><p>Sanitaryware connections, shower plumbing, replacement fittings and pipework alterations. Tell me what is changing and what will stay.</p></div><div class="card item"><h3>Radiators and pipework</h3><p>Radiators, valves, towel rails and associated plumbing. Send dimensions and photographs where useful.</p></div></div></div>
<div class="wrap section"><h2>Urgent and out-of-hours enquiries</h2><p>Emergency and out-of-hours callouts, including overnight, are subject to availability. I may not answer immediately; call or leave a message with your postcode and the problem. Response times and attendance are not guaranteed. If water is escaping, isolate it only if safe to do so.</p></div>
<div class="wrap section"><h2>Other South West London areas</h2><p>Coverage is confirmed for each job. Merton includes Wimbledon and Morden; the pages help you send the right enquiry details.</p><div class="pill-links">{related}</div><p><a href="/plumber-guildford">Guildford base and Surrey plumbing</a></p></div>
<div class="wrap section"><h2>Questions before arranging a visit</h2>{faq_html}</div>
<div class="wrap section"><h2>Discuss your {escape(name)} plumbing job</h2><p>Speak directly with Nigel. Send the postcode and details to discuss whether I can help.</p><a class="btn btn-primary" href="/request-quote">Request a Quote</a></div>
</body></html>""")
