"""Assemble the reviewed public-site allowlist into dist/public-site for Pages."""

from __future__ import annotations

from datetime import date, datetime
from html import escape
import json
from pathlib import Path
import re
import shutil
from zoneinfo import ZoneInfo

from build_housing_insights import build_page


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "dist" / "public-site"

# Keep this list intentionally explicit: repository-root review files, local
# artifacts, dependencies, and internal application source are never published.
PUBLIC_FILES = (
    "CNAME",
    "404.html",
    "index.html",
    "about.html",
    "services.html",
    "resources.html",
    "policy.html",
    "privacy-policy.html",
    "secure-paperwork.html",
    "forms/anchor-medicaid-verification-consent.pdf",
    "forms/montana-tss-referral.pdf",
    "forms/anchor-tss-referral-fillable.pdf",
    "careers/index.html",
    "partners/index.html",
    "community-board/index.html",
    "housing-insights/index.html",
    "waivertrack/index.html",
    "styles.css",
    "script.js",
    "robots.txt",
    "sitemap.xml",
    "anchor-logo.png",
    "anchor-logo-display.webp",
    "anchor-favicon.png",
    "alex-ceo-picture.png",
    "alex-ceo-picture-display.webp",
    "scotty-housing-navigator.jpg",
    "scotty-housing-navigator pic.jpg",
)
GENERATED_FILES = {"housing-insights/index.html"}
CONFIG_PATH = ROOT / ".github" / "site-tools" / "public_site_config.json"


def board_has_current_listing(config: dict, today: date) -> bool:
    return bool(config.get("community_board_enabled")) and any(
        not item.get("expires") or date.fromisoformat(item["expires"]) >= today
        for item in config.get("community_board_listings", [])
    )


def render_holidays(config: dict, today: date | None = None) -> str:
    today = today or datetime.now(ZoneInfo("America/Denver")).date()
    upcoming = []
    for holiday in config["holidays"]:
        holiday_date = date.fromisoformat(holiday["date"])
        if holiday_date >= today:
            upcoming.append((holiday, holiday_date))
    if not upcoming:
        return ""

    entries = []
    names_closed = []
    names_early: dict[str, list[str]] = {}
    for holiday, holiday_date in upcoming:
        name = escape(holiday["name"])
        display_date = escape(f"{holiday_date.strftime('%A, %B')} {holiday_date.day}, {holiday_date.year}")
        if holiday["kind"] == "early_close":
            close_time = escape(holiday["time"])
            names_early.setdefault(holiday["time"], []).append(name)
            detail = f" &mdash; office closes at {close_time}"
        elif holiday["kind"] == "closed":
            names_closed.append(name)
            detail = " &mdash; office closed"
        else:
            raise ValueError(f"Unsupported holiday type: {holiday['kind']!r}")
        entries.append(
            f'<li><strong>{name}:</strong> <time datetime="{holiday_date.isoformat()}">{display_date}</time>{detail}</li>'
        )

    descriptions = []
    for close_time, names in names_early.items():
        descriptions.append(f"office closes at {escape(close_time)} on {' and '.join(names)}")
    if names_closed:
        descriptions.append(f"office is closed on {' and '.join(names_closed)}")
    summary = "Anchor Support Service LLC will observe the following holiday schedule: " + "; ".join(descriptions) + "."
    return (
        '<section class="contact-detail-card contact-detail-card-wide holiday-closure-card" '
        'id="holiday-office-closures" aria-labelledby="holiday-office-closures-title">'
        '<h3 id="holiday-office-closures-title">Upcoming Holiday Office Closures</h3>'
        f'<ul class="holiday-closure-dates">{"".join(entries)}</ul>'
        f'<p>{summary} Regular business hours are {config["business_hours"]}, {config["appointments_lower"]}.</p>'
        '<p>Messages received during these closures will be reviewed when regular business operations resume. '
        'Thank you for your understanding, and we wish our clients, partners, and community a safe and peaceful holiday season.</p>'
        '</section>'
    )


def render_staff_profiles(profiles: list[dict]) -> str:
    cards = []
    for profile in profiles:
        required = {"name", "role", "bio", "approved"}
        if not required.issubset(profile) or profile["approved"] is not True:
            raise ValueError("Staff profiles require approved submissions before publication")
        bio = escape(profile["bio"])
        if not bio.strip() and profile.get("name_role_only") is not True:
            raise ValueError("Approved staff profiles must include a reviewed biography")
        photo = '<span class="staff-profile-initials" aria-hidden="true">'+escape(''.join(word[0] for word in profile['name'].split()[:2]))+'</span>'
        if profile.get("photo"):
            photo = f'<img class="staff-profile-photo" src="{escape(profile["photo"], quote=True)}" alt="{escape(profile["photo_alt"])}" loading="lazy" decoding="async" />'
        cards.append(
            '<article class="staff-profile-card">'
            f'{photo}<div><h3>{escape(profile["name"])}</h3>'
            f'<p class="staff-profile-role">{escape(profile["role"])}</p>'
            + (f'<p>{bio}</p>' if bio.strip() else '')+'</div></article>'
        )
    return "\n".join(cards)


def render_board_listings(config: dict) -> str:
    listings = config.get("community_board_listings", [])
    if not config.get("community_board_enabled", False) or not listings:
        return (
            '<div class="community-board-empty" role="status">'
            '<h2>No current requests</h2>'
            '<p>This board shares general, staff-reviewed requests for essential household items and helps coordinate offers from the community. '
            'Anchor staff review and coordinate any approved requests. There are no requests published right now; please check back later.</p>'
            '<p>To learn more, <a href="/#contact">contact Anchor</a>. Do not send personal, health, or identifying information. '
            'Items are not guaranteed to be distributed, and contributors do not contact clients directly.</p>'
            '</div>'
        )
    cards = []
    statuses = {"Requested", "Coordinating", "Fulfilled"}
    allowed_fields = {"title", "category", "description", "date_posted", "expires", "status", "approved", "published_by_staff"}
    unsafe_content = re.compile(r"(?:[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|https?://|\$|\b(?:donat(?:e|ion)|fundrais(?:e|ing)|payment|tax[- ]deductible|SSN|social security|date of birth|Medicaid ID|client ID|case number)\b|\b\d{3}[-.)\s]\d{3}[-.\s]\d{4}\b)", re.I)
    for item in listings:
        if set(item) - allowed_fields:
            raise ValueError("Community Board entries may not contain contact or unapproved fields")
        if item.get("approved") is not True or item.get("published_by_staff") is not True:
            raise ValueError("Community Board entries need owner approval and staff publication approval")
        for field in ("title", "category", "description", "date_posted", "status"):
            if not str(item.get(field, "")).strip():
                raise ValueError(f"Community Board entry missing {field}")
        posted = date.fromisoformat(item["date_posted"])
        expiration = date.fromisoformat(item["expires"]) if item.get("expires") else None
        if expiration and expiration < posted:
            raise ValueError("Community Board expiration must be on or after the posting date")
        if item["status"] not in statuses:
            raise ValueError("Unsupported Community Board status")
        if len(item["description"]) > 420 or any(unsafe_content.search(str(item[field])) for field in ("title", "category", "description")):
            raise ValueError("Community Board content needs a general, non-identifying staff review")
        if expiration and expiration < datetime.now(ZoneInfo("America/Denver")).date():
            continue
        expire_html = f'<p><strong>Expires:</strong> <time datetime="{expiration.isoformat()}">{escape(expiration.strftime("%B "))}{expiration.day}, {expiration.year}</time></p>' if expiration else ""
        cards.append(
            '<article class="community-board-card">'
            f'<p class="community-board-status status-{item["status"].casefold()}">{escape(item["status"])}</p>'
            f'<p class="eyebrow">{escape(item["category"])}</p><h2>{escape(item["title"])}</h2>'
            f'<p>{escape(item["description"])}</p>'
            f'<p><strong>Date posted:</strong> <time datetime="{posted.isoformat()}">{escape(posted.strftime("%B "))}{posted.day}, {posted.year}</time></p>'
            f'{expire_html}<a class="button button-primary" href="/#contact">Contact Anchor</a></article>'
        )
    return "\n".join(cards) if cards else '<div class="community-board-empty" role="status"><h2>No current requests</h2><p>There are no active community requests posted right now. Please check back later.</p><p><a href="/#contact">Contact Anchor for general information</a>.</p></div>'


def render_tokens(html: str, config: dict, today: date | None = None) -> str:
    if config["intake_status"] != "open":
        raise ValueError("WEB-021 preserves the current live status: new-client inquiries are open")
    if config["hiring_status"] != "closed":
        raise ValueError("A hiring-status change requires separately approved Careers content")
    phone = escape(config["phone_display"])
    email = escape(config["email"])
    values = {
        "{{COMPANY_NAME}}": escape(config["company_name"]),
        "{{PHONE_DISPLAY}}": phone,
        "{{PHONE_TEL}}": escape(config["phone_tel"], quote=True),
        "{{PHONE_E164}}": escape(config["phone_e164"], quote=True),
        "{{FAX_DISPLAY}}": escape(config["fax_display"]),
        "{{FAX_E164}}": escape(config["fax_e164"], quote=True),
        "{{EMAIL}}": email,
        "{{EMAIL_HREF}}": escape(config["email"], quote=True),
        "{{NPI}}": escape(config["npi"], quote=True),
        "{{OFFICE_ADDRESS}}": escape(config["office_address"]),
        "{{OFFICE_CITY}}": escape(config["office_city"]),
        "{{OFFICE_LOCALITY}}": escape(config["office_locality"]),
        "{{OFFICE_POSTAL_CODE}}": escape(config["office_postal_code"]),
        "{{OFFICE_REGION_CODE}}": escape(config["office_region_code"]),
        "{{MAP_URL}}": escape(config["map_url"], quote=True).replace("&amp;amp;", "&amp;"),
        "{{BUSINESS_HOURS}}": config["business_hours"],
        "{{APPOINTMENT_LABEL}}": escape(config["appointments"]),
        "{{APPOINTMENT_LOWER}}": escape(config["appointments_lower"]),
        "{{MAILING_ADDRESS}}": "<br />".join(escape(line) for line in config["mailing_address_lines"]),
        "{{INTAKE_HERO}}": '<strong>Start an inquiry or check current availability.</strong> The secure guided link shows whether applications are open, waitlisted or paused. An inquiry does not guarantee services or determine eligibility.',
        "{{INTAKE_CONTACT}}": 'Start with your name and email using the guided forms link, or contact us for help. The secure page shows current application, waitlist or pause availability. An inquiry does not guarantee services, housing, financial assistance, Medicaid approval, Tenancy Support Services eligibility, prior authorization, or approval by another agency or program.',
        "{{FINANCIAL_BOUNDARIES}}": "Anchor Support Service LLC is not an ongoing rental assistance program. Eligible individuals may qualify for limited assistance with rental application fees, security deposits or other authorized housing stabilization needs, subject to applicable program requirements, prior authorization and funding availability. Financial assistance and housing placement are not guaranteed.",
        "{{HOME_HIRING_HEADING}}": "No Current Openings",
        "{{HOME_HIRING_COPY}}": "We are not accepting new employment applications at this time. Please check the Careers page for future opportunities.",
        "{{CAREERS_STATUS}}": "We Are Not Currently Hiring",
        "{{HOLIDAY_NOTICE}}": render_holidays(config, today),
        "{{STAFF_PROFILES}}": render_staff_profiles(config.get("approved_staff_profiles", [])),
        "{{BOARD_LISTINGS}}": render_board_listings(config),
        "{{BOARD_ROBOTS}}": "index, follow" if board_has_current_listing(config, today or datetime.now(ZoneInfo("America/Denver")).date()) else "noindex, follow",
    }
    for token, value in values.items():
        html = html.replace(token, value)
    if "{{" in html or "}}" in html:
        raise ValueError("Unresolved token in a public page")
    return html


def main() -> None:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    missing = [rel for rel in PUBLIC_FILES if rel not in GENERATED_FILES and not (ROOT / rel).is_file()]
    if missing:
        raise SystemExit("Missing required public files: " + ", ".join(missing))

    dist = ROOT / "dist"
    dist.mkdir(parents=True, exist_ok=True)
    if OUTPUT.is_symlink() or OUTPUT.absolute().parent.resolve() != dist.resolve() or OUTPUT.name != "public-site":
        raise SystemExit("Refusing to publish outside dist/public-site")
    if OUTPUT.exists() and (not OUTPUT.is_dir() or not (OUTPUT / ".nojekyll").is_file()):
        raise SystemExit("Refusing to write into dist/public-site without its generated-output marker")

    expected = set(PUBLIC_FILES) | {".nojekyll"}
    if OUTPUT.exists():
        paths = list(OUTPUT.rglob("*"))
        symlinks = sorted(path.relative_to(OUTPUT).as_posix() for path in paths if path.is_symlink())
        if symlinks:
            raise SystemExit("Symlinks are not permitted in the generated output: " + ", ".join(symlinks))
        existing = {path.relative_to(OUTPUT).as_posix() for path in paths if path.is_file()}
        unexpected = sorted(existing - expected)
        if unexpected:
            raise SystemExit("Unexpected files in generated output: " + ", ".join(unexpected))

    OUTPUT.mkdir(parents=True, exist_ok=True)
    for rel in PUBLIC_FILES:
        if rel in GENERATED_FILES:
            continue
        source = ROOT / rel
        target = OUTPUT / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix.lower() == ".html" and rel != "waivertrack/index.html":
            target.write_text(render_tokens(source.read_text(encoding="utf-8-sig"), config), encoding="utf-8", newline="\n")
        else:
            shutil.copy2(source, target)
    build_page(
        ROOT / "housing-insights" / "housing-insights-data.json",
        ROOT / "housing-insights" / "page-template.html",
        OUTPUT / "housing-insights" / "index.html",
    )
    insights = OUTPUT / "housing-insights" / "index.html"
    insights.write_text(render_tokens(insights.read_text(encoding="utf-8"), config), encoding="utf-8", newline="\n")
    board = OUTPUT / "community-board" / "index.html"
    board.parent.mkdir(parents=True, exist_ok=True)
    board_source = ROOT / "community-board" / "index.html"
    board.write_text(render_tokens(board_source.read_text(encoding="utf-8-sig"), config), encoding="utf-8", newline="\n")
    if board_has_current_listing(config, datetime.now(ZoneInfo("America/Denver")).date()):
        sitemap = OUTPUT / "sitemap.xml"
        sitemap_html = sitemap.read_text(encoding="utf-8")
        if "https://anchorsupportservice.com/community-board/" not in sitemap_html:
            sitemap_html = sitemap_html.replace("</urlset>", "  <url><loc>https://anchorsupportservice.com/community-board/</loc><changefreq>weekly</changefreq><priority>0.6</priority></url>\n</urlset>")
            sitemap.write_text(sitemap_html, encoding="utf-8", newline="\n")
    # This standard Pages marker also identifies a prior generated directory.
    (OUTPUT / ".nojekyll").touch()
    actual = {path.relative_to(OUTPUT).as_posix() for path in OUTPUT.rglob("*") if path.is_file()}
    if actual != expected:
        raise SystemExit("Published output does not match the explicit file allowlist")

    print(f"Assembled {len(PUBLIC_FILES)} allowlisted public files in {OUTPUT}")
    for rel in PUBLIC_FILES:
        print(f"  {rel}")


if __name__ == "__main__":
    main()
