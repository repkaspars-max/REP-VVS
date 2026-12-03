#!/usr/bin/env python3
"""Generate static HTML pages from the approved RepVVS Page copy."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "public"
SITE = "https://www.repvvs.ax"
CSS_V = "20261203-9"
SITEMAP_LASTMOD = "2026-12-03"

NAV = [
    ("hem", "/", "Hem"),
    ("tjanster", "/tjanster/", "VVS-tjänster"),
    ("daikin", "/daikin/", "Daikin"),
    ("kontakt", "/kontakt/", "Kontakt"),
]

ICONS = {
    "installation": """<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>""",
    "badrum": """<path d="M4 12h16"/><path d="M6 12v6a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2v-6"/><path d="M8 12V7a4 4 0 0 1 8 0"/>""",
    "nybyggnation": """<path d="M3 21h18"/><path d="M5 21V10l7-6 7 6v11"/><path d="M10 21v-6h4v6"/>""",
    "entreprenad": """<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>""",
    "varme": """<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>""",
    "ventilation": """<path d="M3 8c4-4 6 4 10 0s6 4 8 0"/><path d="M3 16c4-4 6 4 10 0s6 4 8 0"/>""",
    "pin": """<path d="M12 21s7-6.2 7-11.2A7 7 0 0 0 5 9.8C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.2"/>""",
    "badge": """<path d="M12 3 19 6.5v5.3c0 4.3-2.9 7.9-7 9.2-4.1-1.3-7-4.9-7-9.2V6.5L12 3z"/><path d="m8.8 12 2.1 2.1 4.3-4.4"/>""",
    "drop": """<path d="M12 3s6 6.2 6 10.2A6 6 0 0 1 6 13.2C6 9.2 12 3 12 3z"/>""",
}


SERVICES = [
    (
        "installation",
        "Installation, service och underhåll",
        "Installationer, service och underhåll av värmepumpar och värmesystem samt vatten och avlopp.",
    ),
    (
        "badrum",
        "Badrum och våtutrymmen",
        "VVS-arbete och rådgivning vid renovering av badrum och andra våtutrymmen på Åland. Ta gärna kontakt redan i planeringsstadiet.",
    ),
    (
        "nybyggnation",
        "Nybyggnation",
        "VVS-arbete och rådgivning vid nybyggnationer, för bästa möjliga slutresultat.",
    ),
    (
        "entreprenad",
        "Kyl- och VVS-entreprenad",
        "Från stambyte på tappvattenrör, värmerör och avloppsrör till ventilation och vattenburen golvvärme.",
    ),
    (
        "varme",
        "Värmepumpar och värme",
        "Installation, service och underhåll av värmepumpar och värmesystem — inklusive luftvärmepumpar, bergvärme och anslutning till fjärrvärme.",
    ),
    (
        "ventilation",
        "Ventilation",
        "Projektering, montering och injustering av ventilationssystem samt från- och tilluftssystem med värmeåtervinning.",
    ),
]


def icon(name: str) -> str:
    return f"""<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>"""


def picture(
    stem: str,
    alt: str,
    *,
    width: int = 1024,
    height: int = 768,
    lazy: bool = True,
    priority: bool = False,
    sizes: str = "(min-width: 72rem) 1120px, 100vw",
    has_640: bool = True,
    ext_fallback: str = "jpg",
) -> str:
    attrs = f'alt="{alt}" width="{width}" height="{height}" decoding="async"'
    if priority:
        attrs += ' fetchpriority="high"'
    if lazy:
        attrs += ' loading="lazy"'
    else:
        attrs += ' loading="eager"'
    if has_640:
        avif = f"/images/{stem}-640.avif 640w, /images/{stem}.avif {width}w"
        webp = f"/images/{stem}-640.webp 640w, /images/{stem}.webp {width}w"
        jpg = f"/images/{stem}-640.jpg 640w, /images/{stem}.jpg {width}w"
        return f"""<picture>
  <source type="image/avif" srcset="{avif}" sizes="{sizes}">
  <source type="image/webp" srcset="{webp}" sizes="{sizes}">
  <img src="/images/{stem}.jpg" srcset="{jpg}" sizes="{sizes}" {attrs}>
</picture>"""
    return f"""<picture>
  <source type="image/avif" srcset="/images/{stem}.avif">
  <source type="image/webp" srcset="/images/{stem}.webp">
  <img src="/images/{stem}.{ext_fallback}" {attrs}>
</picture>"""


def logo(white: bool = False) -> str:
    stem = "logo-white" if white else "logo"
    ext = "png"
    alt = "REP VVS"
    return f"""<picture>
  <source type="image/webp" srcset="/images/{stem}.webp?v={CSS_V}">
  <img src="/images/{stem}.{ext}?v={CSS_V}" alt="{alt}" width="800" height="241" decoding="async">
</picture>"""


def header(current: str) -> str:
    links = []
    for key, href, label in NAV:
        cur = ' aria-current="page"' if key == current else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    logo_current = ' aria-current="page"' if current == "hem" else ""
    return f"""<header class="site-header">
  <div class="inner header-inner">
    <div class="header-row">
      <a class="logo" href="/"{logo_current} aria-label="REP VVS">{logo()}</a>
      <a class="btn btn-primary btn-sm header-call" href="tel:+35818525060">Ring oss</a>
      <nav class="site-nav" aria-label="Huvudmeny">
        {"".join(links)}
      </nav>
    </div>
  </div>
</header>"""


def footer(current: str) -> str:
    links = []
    for key, href, label in NAV:
        cur = ' aria-current="page"' if key == current else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    policy_cur = ' aria-current="page"' if current == "integritet" else ""
    credits_cur = ' aria-current="page"' if current == "bildkallor" else ""
    return f"""<footer class="site-footer">
  <div class="inner footer-inner">
    <div class="footer-grid">
      <div>
        <div class="footer-logo">{logo(white=True)}</div>
        <p class="prose">Auktoriserat VVS-företag på Åland. Tjänster för hushåll, fastighetsbolag och småindustri inom värme, kyla, ventilation, vatten och avlopp.</p>
      </div>
      <div>
        <h3>Hitta hit</h3>
        <p class="prose">Godbyvägen 395, 22150 Jomala</p>
        <p class="prose mt-35">Mån–fre 09.00–16.30 (Ring före)</p>
        <a class="footer-accent" href="https://goo.gl/maps/2fwezkHx8L3SXbyY8" rel="noopener noreferrer">Öppna karta</a>
      </div>
      <div>
        <h3>Kontakt</h3>
        <p class="prose"><a href="tel:+35818525060">+358 18 525 060</a></p>
        <p class="prose mt-35"><a href="mailto:info@repvvs.ax">info@repvvs.ax</a></p>
        <a class="footer-accent" href="https://www.facebook.com/REPVVS" rel="noopener noreferrer">Följ oss på Facebook</a>
      </div>
      <div>
        <h3>Sidor</h3>
        <div class="footer-links">
          {"".join(links)}
        </div>
      </div>
    </div>
    <div class="footer-meta">
      <span>©2026 REP VVS</span>
      <span><a href="/integritetspolicy/"{policy_cur}>Integritetspolicy</a> · <a href="/bildkallor/"{credits_cur}>Bildkällor</a></span>
    </div>
  </div>
</footer>"""


def page_hero(eyebrow: str, title: str, intro: str, img: tuple[str, str] | None) -> str:
    if img:
        media = f"""<div class="hero-media">{picture(img[0], img[1], lazy=False, sizes="100vw")}</div>
    <div class="hero-overlay">"""
        klass = "hero page-hero"
    else:
        media = '<div class="hero-overlay">'
        klass = "hero page-hero page-hero-plain"
    return f"""<section class="{klass}">
  <div class="hero-stack">
    {media}
      <div class="inner hero-copy">
        <p class="kicker">{eyebrow}</p>
        <h1 class="page-title">{title}</h1>
        <p class="lead">{intro}</p>
      </div>
    </div>
  </div>
</section>"""


def breadcrumbs(crumbs: list[tuple[str, str]]) -> str:
    items = []
    for i, (name, url) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            items.append(f'<li><span aria-current="page">{name}</span></li>')
        else:
            items.append(f'<li><a href="{url}">{name}</a></li>')
    return (
        '<nav class="breadcrumbs" aria-label="Du är här">'
        f'<div class="inner"><ol>{"".join(items)}</ol></div>'
        "</nav>"
    )


def abs_url(path: str) -> str:
    if path.startswith("http"):
        return path
    return f"{SITE}{path}"


def business_schema() -> dict:
    services = []
    for key, name, description in SERVICES:
        services.append(
            {
                "@type": "Service",
                "name": name,
                "description": description,
                "url": f"{SITE}/tjanster/#{key}",
                "areaServed": {"@id": f"{SITE}/#area-aland"},
                "provider": {"@id": f"{SITE}/#business"},
            }
        )
    services.append(
        {
            "@type": "Service",
            "name": "Daikin värmepumpar och inomhusluft",
            "description": "Officiell Daikin-återförsäljare på Åland och auktoriserad montör av produkter från Daikin — för värme, kyla, varmvatten och inomhusluft.",
            "url": f"{SITE}/daikin/",
            "areaServed": {"@id": f"{SITE}/#area-aland"},
            "provider": {"@id": f"{SITE}/#business"},
        }
    )
    return {
        "@context": "https://schema.org",
        "@type": ["HVACBusiness", "Plumber"],
        "@id": f"{SITE}/#business",
        "name": "REP VVS",
        "legalName": "REP VVS AB",
        "url": f"{SITE}/",
        "logo": f"{SITE}/images/logo.png",
        "image": f"{SITE}/images/og-share.png",
        "telephone": "+35818525060",
        "email": "info@repvvs.ax",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Godbyvägen 395",
            "postalCode": "22150",
            "addressLocality": "Jomala",
            "addressRegion": "Åland",
            "addressCountry": "AX",
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": 60.1479144,
            "longitude": 19.9500612,
        },
        "hasMap": "https://goo.gl/maps/2fwezkHx8L3SXbyY8",
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
            ],
            "opens": "09:00",
            "closes": "16:30",
        },
        "areaServed": [
            {
                "@type": "AdministrativeArea",
                "@id": f"{SITE}/#area-aland",
                "name": "Åland",
            },
            {"@type": "City", "name": "Jomala"},
            {"@type": "City", "name": "Mariehamn"},
        ],
        "sameAs": ["https://www.facebook.com/REPVVS"],
        "description": (
            "Auktoriserat VVS-företag på Åland och officiell Daikin-återförsäljare. "
            "Installation, service och underhåll inom värme, kyla, ventilation, vatten och avlopp. "
            "Öppettider mån–fre 09.00–16.30, ring före."
        ),
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "VVS-tjänster",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": service} for service in services
            ],
        },
    }


def breadcrumb_schema(crumbs: list[tuple[str, str]]) -> dict:
    elements = []
    for i, (name, url) in enumerate(crumbs, start=1):
        elements.append(
            {
                "@type": "ListItem",
                "position": i,
                "name": name,
                "item": abs_url(url),
            }
        )
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": elements,
    }


def json_ld_block(*graphs: dict) -> str:
    parts = []
    for graph in graphs:
        payload = json.dumps(graph, ensure_ascii=False, indent=2)
        parts.append(f'<script type="application/ld+json">\n{payload}\n</script>')
    return "\n".join(parts)


def layout(
    *,
    title: str,
    description: str,
    canonical: str,
    current: str,
    body: str,
    og_title: str | None = None,
    robots: str | None = None,
    crumbs: list[tuple[str, str]] | None = None,
    include_schema: bool = True,
) -> str:
    og_title = og_title or title
    robots_tag = (
        f'  <meta name="robots" content="{robots}">\n' if robots else ""
    )
    canonical_tag = (
        f'  <link rel="canonical" href="{canonical}">\n' if canonical else ""
    )
    crumb_html = breadcrumbs(crumbs) if crumbs else ""
    schemas: list[dict] = []
    if include_schema:
        schemas.append(business_schema())
        if crumbs:
            schemas.append(breadcrumb_schema(crumbs))
    schema_html = ("\n" + json_ld_block(*schemas)) if schemas else ""
    return f"""<!DOCTYPE html>
<html lang="sv">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
{robots_tag}{canonical_tag}  <meta name="theme-color" content="#004F73">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="REP VVS">
  <meta property="og:locale" content="sv_FI">
  <meta property="og:title" content="{og_title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}/images/og-share.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="REP VVS — auktoriserat VVS-företag på Åland">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{og_title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{SITE}/images/og-share.png">
  <meta name="twitter:image:alt" content="REP VVS — auktoriserat VVS-företag på Åland">
  <link rel="icon" href="/favicon.ico?v={CSS_V}" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png?v={CSS_V}">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png?v={CSS_V}">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png?v={CSS_V}">
  <link rel="preload" href="/fonts/source-sans-3-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/css/styles.css?v={CSS_V}">
{schema_html}
</head>
<body>
  <a class="skip-link" href="#innehall">Hoppa till innehållet</a>
  {header(current)}
  {crumb_html}
  <main id="innehall">
    {body}
  </main>
  {footer(current)}
  <script src="/js/main.js" defer></script>
</body>
</html>
"""


def service_cards(as_links: bool) -> str:
    items = []
    for key, title, text in SERVICES:
        inner = f"""<div class="icon-wrap">{icon(key)}</div>
        <h3>{title}</h3>
        <p class="prose">{text}</p>"""
        if as_links:
            items.append(f'<a class="card card-link" href="/tjanster/#{key}">{inner}</a>')
        else:
            items.append(
                f'<div class="card" id="{key}"><div class="mb-7">{icon(key)}</div><h3>{title}</h3><p class="prose">{text}</p></div>'
            )
    return '<div class="card-grid">' + "".join(items) + "</div>"


def home() -> str:
    reasons = [
        (
            "pin",
            "På plats på Åland",
            "Vi finns i Jomala och hjälper dig i Mariehamn, Jomala och på övriga Åland.",
        ),
        (
            "badge",
            "Auktoriserat VVS-företag",
            "Med lång erfarenhet av branschen. Vi arbetar med hushåll, fastighetsbolag och småindustri.",
        ),
        (
            "drop",
            "Officiell Daikin-återförsäljare",
            "Officiell återförsäljare på Åland och auktoriserad montör av produkter från Daikin — för värme, kyla, varmvatten och inomhusluft.",
        ),
        (
            "installation",
            "Installation, service och underhåll",
            "Vi tar nyinstallationer, service och underhåll — bland annat värmepumpar, badrum och ventilation. Vi välkomnar både små och stora projekt. Kontakta oss gärna redan i planeringsstadiet.",
        ),
    ]
    reasons_html = "".join(
        f'<div class="card why-card"><div class="icon-wrap">{icon(key)}</div>'
        f'<h3>{title}</h3><p class="prose">{text}</p></div>'
        for key, title, text in reasons
    )
    gallery = [
        ("daikin-utomhus", "Daikin-värmepump installerad utomhus vid en villa", True),
        ("varmepump", "Närbild av en Daikin-värmepump i vintermiljö", False),
        ("daikin-inomhus", "Inomhusdel av luftvärmepump i ett sovrum", False),
        ("tece3", "Modernt badrum med vägghängd wc och spolknapp", False),
        ("tece1", "Dusch med golvränna i grå klinker", False),
        ("badrum", "Tvättställ med väggmonterad blandare", False),
        ("installation", "Badrum med inbyggd wc-modul och spolknapp", False),
        ("tece2", "Spolknapp i ett ljust badrum", False),
        ("tvattstuga", "Tvättstuga med värmesystem och vitvaror", False),
    ]
    photos = []
    for stem, alt, featured in gallery:
        klass = "photo photo-featured" if featured else "photo"
        sizes = "100vw" if featured else "(min-width: 72rem) 360px, (min-width: 40rem) 50vw, 100vw"
        photos.append(f'<div class="{klass}">{picture(stem, alt, sizes=sizes)}</div>')

    return f"""
<section class="hero">
  <div class="hero-stack">
    <div class="hero-media">{picture("hero", "Värmepump installerad utomhus på en trall vid ett hus", width=1920, height=1280, lazy=False, priority=True, sizes="100vw")}</div>
    <div class="hero-overlay">
      <div class="inner hero-copy">
        <p class="kicker">Officiell Daikin-återförsäljare på Åland</p>
        <h1>Auktoriserad VVS på Åland — för installation, service och underhåll</h1>
        <p class="lead">Ett auktoriserat VVS-företag i Jomala och officiell Daikin-återförsäljare. Vi hjälper hushåll, fastighetsbolag och småindustri i Mariehamn, Jomala och på övriga Åland.</p>
        <div class="hero-actions">
          <a class="btn btn-inverted" href="tel:+35818525060">Ring oss</a>
          <a class="btn btn-ghost" href="/kontakt/#offert">Begär offert</a>
        </div>
      </div>
    </div>
  </div>
</section>

<div class="bg-base home-after-hero">
  <div class="inner why-section">
    <p class="kicker kicker-blue">REP VVS</p>
    <h2>Varför välja REP VVS</h2>
    <ul class="trust-strip" aria-label="Kort om företaget">
      <li>Auktoriserat VVS-företag</li>
      <li>Officiell Daikin-återförsäljare</li>
      <li>Jomala och Mariehamn</li>
    </ul>
    <div class="why-grid">{reasons_html}</div>
  </div>
</div>

<section class="section bg-subtle">
  <div class="inner">
    <p class="kicker kicker-blue">Våra tjänster</p>
    <h2>Allt inom VVS på Åland — med god service och hög kvalité</h2>
    <p class="lead mb-2 max-40">REP VVS erbjuder VVS-arbeten med god service och hög kvalité tillsammans med våra utvalda leverantörer och samarbetspartners.</p>
    {service_cards(True)}
  </div>
</section>

<section class="section bg-base">
  <div class="inner">
    <p class="kicker kicker-blue">Galleri</p>
    <h2>Miljöer och installationer</h2>
    <p class="prose mb-175 max-38">Bilder från den befintliga sajten — badrum, våtutrymmen och installationer.</p>
    <div class="photo-grid">{"".join(photos)}</div>
  </div>
</section>

<section class="section bg-subtle">
  <div class="inner">
    <p class="kicker kicker-blue">Daikin på Åland</p>
    <h2>Officiell återförsäljare och auktoriserad montör</h2>
    <p class="lead max-40">REP VVS är officiell Daikin-återförsäljare på Åland och auktoriserad montör av produkter från Daikin — för värme, kyla, varmvatten och inomhusluft.</p>
    <p class="prose mt-11"><a href="/daikin/">Läs mer om Daikin-värmepumpar</a></p>
  </div>
</section>

<section class="cta-band">
  <div class="inner">
    <p class="kicker">Vi svarar på allt</p>
    <h2>Ring oss och boka in ett besök</h2>
    <p class="lead">Vi hjälper dig på Åland att bygga nytt, renovera eller installera.</p>
    <div class="hero-actions">
      <a class="btn btn-inverted" href="tel:+35818525060">Ring oss · +358 18 525 060</a>
      <a class="btn btn-ghost" href="/kontakt/#offert">Begär offert</a>
    </div>
  </div>
</section>
"""


def tjanster() -> str:
    return f"""
{page_hero(
    "Våra tjänster",
    "VVS-tjänster på Åland",
    "REP VVS erbjuder VVS-arbeten på Åland med god service och hög kvalité tillsammans med våra utvalda leverantörer och samarbetspartners.",
    ("badrum", "Tvättställ med väggmonterad blandare"),
)}
<section class="section bg-base">
  <div class="inner">
    <h2>Inom vatten, värme, kyla och ventilation</h2>
    <p class="prose max-46">Inom vatten, värme, kyla och ventilation utför vi bland annat: installationer, service och underhåll av värmepumpar och värmesystem samt vatten och avlopp. VVS-arbete och rådgivning vid nybyggnationer samt vid renovering av badrum och andra våtutrymmen. Ta gärna kontakt med oss redan i planeringsstadiet för bästa möjliga slutresultat!</p>
    <div class="mt-2">{service_cards(False)}</div>
  </div>
</section>
<section class="section bg-subtle">
  <div class="inner">
    <h2>Allt inom kyl- och VVS-entreprenad</h2>
    <p class="prose max-46">Vi välkomnar alla VVS-uppdrag — från stambyte på tappvattenrör, värmerör och avloppsrör till projektering, montering och injustering av ventilationssystem eller vattenburen golvvärme.</p>
    <p class="prose max-46 mt-1">Vi levererar och monterar även vattenberedare och vattenreningsverk. Dessutom fixar vi anslutningar till värmekällor som fjärrvärme, luftvärmepumpar, värmepannor samt från- och tilluftssystem med värmeåtervinning. Vi hjälper dig gärna att optimera din energiförbrukning med energisparande åtgärder.</p>
    <p class="prose max-46 mt-1">Som <a href="/daikin/">officiell Daikin-återförsäljare på Åland</a> installerar och servar vi också Daikin-värmepumpar. <a href="/kontakt/#offert">Kontakta oss i Jomala</a> för offert.</p>
  </div>
</section>
<section class="section bg-base">
  <div class="inner">
    <h2>Avdrag för renoveringsarbeten</h2>
    <p class="prose max-46">Visste du att vissa av dina bygg- och renoveringskostnader går att dra av i deklarationen? Du får till exempel hushållsavdrag för renovering av kök och badrum, samt för bastu och rörarbeten i egnahemshus.</p>
    <p class="prose max-46 mt-1">På <a href="https://www.vero.fi" rel="noopener noreferrer">vero.fi</a> kan du läsa på svenska mer om hur du ska göra med hushållsavdraget i samband med VVS-arbeten.</p>
    <div class="mt-18">
      <a class="btn btn-primary" href="/kontakt/#offert">Begär offert</a>
    </div>
  </div>
</section>
"""


def daikin() -> str:
    cards = [
        (
            "Luft/luft-värmepumpar",
            "Luft/luft-värmepumpar värmer och kyler ditt rum till 80 % med energi som tas ur utomhusluften. Endast 20 % av effekten är elektricitet. Ett exceptionellt energieffektivt sätt att uppnå den perfekta temperaturen året runt.",
            "Kyl och värm ditt hem med förnybar energi från luften runt ditt hus.",
        ),
        (
            "Luft/vatten-värmepumpar",
            "Daikins luft/vatten-värmepumpar utvinner värme ur utomhusluften även när det är så kallt som −28 °C. Med en Daikin luft/vattenvärmepump får du ut 5 kW värme för varje kW el. Om du väljer ett system med solceller blir varmvattenproduktionen nästan gratis.",
            "Energieffektiv uppvärmning, kylning och produktion av varmvatten.",
        ),
        (
            "Bergvärme",
            "Genom att installera en bergvärmepump kan du minska dina energikostnader avsevärt samtidigt som du gör miljön en tjänst. Bergvärmepumpar använder nämligen förnybara energikällor.",
            "Bergvärmepumpar passar perfekt för nybyggnation eller när du vill byta värmesystem.",
        ),
        (
            "Luftrening",
            "Daikins luftrenare minimerar astma och allergiska symptom genom att avlägsna dammpartiklar och pollen från din inomhusluft, samt håller dig frisk genom att filtrera bort och oskadliggöra luftburna bakterier och virus.",
            "Ren luft, för att det är viktigt.",
        ),
    ]
    card_html = "".join(
        f'<div class="card"><h3>{t}</h3><p class="prose">{p1}</p><p class="prose prose-strong mt-7">{p2}</p></div>'
        for t, p1, p2 in cards
    )
    return f"""
{page_hero(
    "Värme, kyla och inomhusluft",
    "Officiell Daikin-återförsäljare på Åland",
    "För dig som söker effektiva och energibesparande lösningar för värme, kyla, varmvatten och inomhusluft är REP VVS officiell Daikin-återförsäljare på Åland och auktoriserad montör av produkter från Daikin.",
    ("daikin-utomhus", "Daikin-värmepump installerad utomhus vid en villa"),
)}
<section class="section bg-base">
  <div class="inner">
    <div class="mb-175">
      <a class="btn btn-primary" href="/kontakt/#offert">Begär offert</a>
    </div>
    <div class="photo-grid mb-2">
      <div class="photo">{picture("varmepump", "Närbild av en Daikin-värmepump i vintermiljö", sizes="(min-width: 72rem) 540px, 100vw")}</div>
      <div class="photo">{picture("daikin-inomhus", "Inomhusdel av luftvärmepump i ett sovrum", sizes="(min-width: 72rem) 540px, 100vw")}</div>
    </div>
    <div class="card-grid">{card_html}</div>
    <p class="prose max-46 mt-2">Vi utför också övriga <a href="/tjanster/">VVS-tjänster på Åland</a>, från badrumsrenovering till ventilation. Kontakta oss i Jomala för rådgivning och offert.</p>
  </div>
</section>
"""


def kontakt() -> str:
    return f"""
{page_hero(
    "Vi finns på Åland",
    "Kontakta oss på Åland",
    "Kontakta oss när du behöver en auktoriserad rörmokare med lång erfarenhet av branschen på Åland. Vi välkomnar allt inom VVS-entreprenad, både små och stora projekt.",
    ("tece1", "Dusch med golvränna i grå klinker"),
)}
<section class="section bg-base">
  <div class="inner split">
    <div>
      <h2>På kontoret</h2>
      <div class="card mb-125">
        <div class="person">
          <div class="person-photo">{picture("kaspars", "Kaspars Repelis, VD på REP VVS", width=512, height=512, has_640=False, sizes="120px")}</div>
          <div class="person-body">
            <h3>Kaspars Repelis</h3>
            <p class="prose prose-strong mb-7">VD</p>
            <p class="prose"><a href="tel:+35818525060">+358 18 525 060</a></p>
            <p class="prose mt-3"><a href="mailto:kaspars@repvvs.ax">kaspars@repvvs.ax</a></p>
          </div>
        </div>
      </div>
      <div class="card">
        <h3>Besöksadress</h3>
        <p class="prose">Godbyvägen 395, 22150 Jomala</p>
        <p class="prose mt-35">Mån–fre 09.00–16.30 (Ring före)</p>
        <a class="map-link" href="https://goo.gl/maps/2fwezkHx8L3SXbyY8" rel="noopener noreferrer">Öppna karta</a>
      </div>
      <div class="card mt-125">
        <h3>Postadress</h3>
        <p class="prose">REP VVS, Post-Kallesväg 3, 22140 Mariehamn</p>
      </div>
      <div class="card mt-125">
        <h3>Fakturor</h3>
        <p class="prose"><a href="mailto:faktura@repvvs.ax">faktura@repvvs.ax</a></p>
      </div>
    </div>
    <div id="offert">
      <h2>Begär offert</h2>
      <p class="prose mb-11">Lämna ditt namn, din e-postadress och ett meddelande. Formuläret öppnar ditt e-postprogram — webbplatsen skickar ingenting själv.</p>
      <form class="card form-card" id="offert-form" action="mailto:info@repvvs.ax" method="post" enctype="text/plain">
        <label class="field">
          <span class="field-label">Namn</span>
          <input type="text" name="namn" id="namn" autocomplete="name" required>
        </label>
        <label class="field">
          <span class="field-label">E-post</span>
          <input type="email" name="epost" id="epost" autocomplete="email" required>
        </label>
        <label class="field">
          <span class="field-label">Meddelande</span>
          <textarea name="meddelande" id="meddelande" rows="5" required></textarea>
        </label>
        <div>
          <button class="btn btn-primary" type="submit">Skicka förfrågan</button>
        </div>
        <p class="form-note prose" id="form-note" hidden>
          Din e-postapp öppnas med meddelandet. Webbplatsen skickar ingenting själv. Du kan också kontakta oss på
          <a href="mailto:info@repvvs.ax">info@repvvs.ax</a> eller
          <a href="tel:+35818525060">+358 18 525 060</a>.
        </p>
      </form>
    </div>
  </div>
</section>
<section class="section section-tight bg-subtle">
  <div class="inner">
    <h2>Vill du jobba hos oss?</h2>
    <p class="prose max-40">Vi söker dig med VVS-certifikat, du gillar vara noggrann och har ordning och reda med dig.</p>
    <p class="prose mt-1">Sök jobb på REP VVS. Skicka din ansökan till <a href="mailto:info@repvvs.ax">info@repvvs.ax</a> eller <a href="mailto:kaspars@repvvs.ax">kaspars@repvvs.ax</a>.</p>
  </div>
</section>
"""


def integritet() -> str:
    return f"""
{page_hero(
    "Webbplatsen",
    "Integritetspolicy",
    "Så här hanteras personuppgifter på denna webbplats.",
    None,
)}
<section class="section bg-base policy">
  <div class="inner">
    <p class="prose">Denna webbplats tillhör REP VVS AB, som driver verksamheten REP VVS på Åland. Kontaktuppgifter: Godbyvägen 395, 22150 Jomala; telefon <a href="tel:+35818525060">+358 18 525 060</a>; e-post <a href="mailto:info@repvvs.ax">info@repvvs.ax</a>.</p>
    <h2>Inga kakor och ingen spårning</h2>
    <p class="prose">Webbplatsen använder inte kakor (cookies), inte analysverktyg och inte annan spårning från tredje part. Vi samlar inte in personuppgifter automatiskt när du besöker sidorna.</p>
    <h2>Kontakt via e-post eller telefon</h2>
    <p class="prose">Om du ringer, skriver e-post eller använder formuläret Begär offert behandlar vi de uppgifter du själv lämnar, för att kunna svara och lämna offert. Formuläret öppnar ditt eget e-postprogram och skickar meddelandet därifrån — webbplatsen lagrar inte formuläruppgifterna.</p>
    <p class="prose">Vi använder inte uppgifterna för automatiserad marknadsföring och säljer dem inte vidare.</p>
    <h2>Frågor</h2>
    <p class="prose">Hör av dig till <a href="mailto:info@repvvs.ax">info@repvvs.ax</a> eller <a href="tel:+35818525060">+358 18 525 060</a> om du vill veta mer om hur vi hanterar personuppgifter.</p>
  </div>
</section>
"""


def bildkallor() -> str:
    return f"""
{page_hero(
    "Webbplatsen",
    "Bildkällor",
    "Källa och licens för fotografier på denna webbplats.",
    None,
)}
<section class="section bg-base policy">
  <div class="inner">
    <h2>Startsida, bakgrundsbild</h2>
    <p class="prose">Hero-bilden på startsidan är en beskuren version av fotografiet <cite>A modern heat pump unit is installed outside a house, set on a wooden platform</cite> av <a href="https://commons.wikimedia.org/wiki/User:Shixart1985" rel="noopener noreferrer">Shixart1985</a>, hämtat från <a href="https://commons.wikimedia.org/wiki/File:A_modern_heat_pump_unit_is_installed_outside_a_house,_set_on_a_wooden_platform.jpg" rel="noopener noreferrer">Wikimedia Commons</a>. Licens: <a href="https://creativecommons.org/licenses/by/2.0/" rel="noopener noreferrer">CC BY 2.0</a>.</p>
    <h2>Övriga fotografier</h2>
    <p class="prose">Övriga fotografier på webbplatsen (galleri, undersidor och porträtt) kommer från REP VVS eget material.</p>
  </div>
</section>
"""


def not_found() -> str:
    return f"""
{page_hero(
    "404",
    "Sidan finns inte",
    "Adressen stämmer inte. Gå till startsidan eller kontakta oss om du inte hittar det du söker.",
    None,
)}
<section class="section bg-base">
  <div class="inner">
    <a class="btn btn-primary" href="/">Till startsidan</a>
    <p class="prose mt-2">Du kan också gå till <a href="/tjanster/">VVS-tjänster</a>, <a href="/daikin/">Daikin</a> eller <a href="/kontakt/">kontakt</a>.</p>
  </div>
</section>
"""


def write(path: Path, html: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    cleaned = "\n".join(line.rstrip() for line in html.splitlines())
    while "\n\n\n" in cleaned:
        cleaned = cleaned.replace("\n\n\n", "\n\n")
    path.write_text(cleaned + "\n", encoding="utf-8")
    print(f"wrote {path} ({path.stat().st_size} bytes)")


def write_robots() -> None:
    text = (
        "User-agent: *\n"
        "Allow: /\n"
        "\n"
        f"Sitemap: {SITE}/sitemap.xml\n"
    )
    path = ROOT / "robots.txt"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path}")


def write_sitemap() -> None:
    pages = [
        ("/", "1.0", "monthly"),
        ("/tjanster/", "0.8", "monthly"),
        ("/daikin/", "0.8", "monthly"),
        ("/kontakt/", "0.8", "monthly"),
        ("/integritetspolicy/", "0.3", "yearly"),
        ("/bildkallor/", "0.3", "yearly"),
    ]
    urls = []
    for path, priority, freq in pages:
        urls.append(
            "  <url>\n"
            f"    <loc>{SITE}{path}</loc>\n"
            f"    <lastmod>{SITEMAP_LASTMOD}</lastmod>\n"
            f"    <changefreq>{freq}</changefreq>\n"
            f"    <priority>{priority}</priority>\n"
            "  </url>"
        )
    text = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    path = ROOT / "sitemap.xml"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path}")


def main() -> None:
    write(
        ROOT / "index.html",
        layout(
            title="VVS-montör på Åland — Mariehamn och Jomala | REP VVS",
            description="Auktoriserat VVS-företag i Jomala och officiell Daikin-återförsäljare på Åland. Installation, service och underhåll för hushåll, fastighetsbolag och småindustri i Mariehamn, Jomala och på övriga Åland.",
            canonical=f"{SITE}/",
            current="hem",
            body=home(),
        ),
    )
    write(
        ROOT / "tjanster" / "index.html",
        layout(
            title="VVS-tjänster på Åland — badrum och värme | REP VVS",
            description="VVS-tjänster på Åland: installation, service och underhåll, badrumsrenovering, värmepumpar, ventilation och nybyggnation. Begär offert från REP VVS i Jomala.",
            canonical=f"{SITE}/tjanster/",
            current="tjanster",
            crumbs=[("Hem", "/"), ("VVS-tjänster", "/tjanster/")],
            body=tjanster(),
        ),
    )
    write(
        ROOT / "daikin" / "index.html",
        layout(
            title="Officiell Daikin-återförsäljare på Åland — REP VVS",
            description="REP VVS är officiell Daikin-återförsäljare på Åland och auktoriserad montör av produkter från Daikin — för värme, kyla, varmvatten och inomhusluft.",
            canonical=f"{SITE}/daikin/",
            current="daikin",
            crumbs=[("Hem", "/"), ("Daikin", "/daikin/")],
            body=daikin(),
        ),
    )
    write(
        ROOT / "kontakt" / "index.html",
        layout(
            title="Kontakta rörmokare i Jomala och på Åland | REP VVS",
            description="Kontakta REP VVS i Jomala när du behöver en auktoriserad rörmokare på Åland. Godbyvägen 395, 22150 Jomala. Tel. +358 18 525 060. Mån–fre 09.00–16.30, ring före.",
            canonical=f"{SITE}/kontakt/",
            current="kontakt",
            crumbs=[("Hem", "/"), ("Kontakt", "/kontakt/")],
            body=kontakt(),
        ),
    )
    write(
        ROOT / "integritetspolicy" / "index.html",
        layout(
            title="Integritetspolicy — REP VVS på Åland",
            description="Så hanterar REP VVS AB personuppgifter. Webbplatsen använder inte kakor eller spårning. Kontakt via e-post eller telefon.",
            canonical=f"{SITE}/integritetspolicy/",
            current="integritet",
            crumbs=[("Hem", "/"), ("Integritetspolicy", "/integritetspolicy/")],
            body=integritet(),
        ),
    )
    write(
        ROOT / "bildkallor" / "index.html",
        layout(
            title="Bildkällor — REP VVS",
            description="Källa och licens för fotografier på webbplatsen.",
            canonical=f"{SITE}/bildkallor/",
            current="bildkallor",
            crumbs=[("Hem", "/"), ("Bildkällor", "/bildkallor/")],
            body=bildkallor(),
        ),
    )
    write(
        ROOT / "404.html",
        layout(
            title="Sidan finns inte — REP VVS",
            description="Adressen stämmer inte. Gå till startsidan eller kontakta oss.",
            canonical="",
            current="hem",
            body=not_found(),
            robots="noindex",
            include_schema=False,
        ),
    )
    write_robots()
    write_sitemap()


if __name__ == "__main__":
    main()
