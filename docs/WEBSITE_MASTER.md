# Anchor Support Service Website Master

The `main` branch of `anchorsupport/anchorsupportservicellc` is the source of truth for the public website. Production uses GitHub Pages with the GitHub Actions build source. The allowlisted public artifact is assembled in `dist/public-site` by `.github/site-tools/build_site.py`; do not publish the repository root directly.

## Approved structure and source files

| Public area | Source of truth |
| --- | --- |
| Homepage, service/eligibility content, intake availability, contact, questionnaire, office location, navigation and footer | `index.html`; repeated business facts are rendered from `.github/site-tools/public_site_config.json` by `.github/site-tools/build_site.py` |
| Shared branding, layout, responsive behavior, mobile navigation and focus styles | `styles.css`, `script.js` |
| Logo, favicon, founder photo and public service photos | `anchor-logo.png`, `anchor-logo-display.webp`, `anchor-favicon.png`, `alex-ceo-picture.png`, `alex-ceo-picture-display.webp`, `scotty-housing-navigator.jpg`, `scotty-housing-navigator pic.jpg` |
| Careers status announcement | `careers/index.html`; the homepage no-openings callout is in `index.html`; the previous applicant PDF is retained in the repository but excluded from the public-site allowlist while applications are closed. |
| Landlord and community partner information | `partners/index.html` |
| Community Needs Board (empty until approved requests are enabled) | `community-board/index.html`, `.github/site-tools/public_site_config.json`, `.github/site-tools/build_site.py`; operating guide: `docs/COMMUNITY_BOARD_OPERATIONS.md` |
| Reusable staff profile cards | `#team` in `index.html` and `render_staff_profiles()` in `.github/site-tools/build_site.py`; approved profiles only, no unapproved staff content is published |
| Curated housing data, community progress, and public reporting | `housing-insights/housing-insights-data.json`, `housing-insights/page-template.html`, generated as `housing-insights/index.html` by `.github/site-tools/build_housing_insights.py` |
| Privacy policy and its compatibility route | `policy.html`, `privacy-policy.html` |
| Referrals & Forms, blank PDF downloads, secure-return instructions | `secure-paperwork.html`, `forms/anchor-medicaid-verification-consent.pdf`, `forms/anchor-tss-referral-fillable.pdf` (primary), `forms/montana-tss-referral.pdf` (prior blank route); verification record: `docs/PUBLIC_FORMS.md` |
| WaiverTrack public landing route | `waivertrack/index.html`; do not change the protected application/authentication from this public-site master |
| Public routes and search indexing | `sitemap.xml`, `robots.txt`, `404.html`, `CNAME` |
| Public file allowlist and publishing protections | `.github/site-tools/build_site.py`, `.github/workflows/static.yml`, `_config.yml` |
| Build and responsive/link/privacy checks | `.github/site-tools/website_qa.py`, `.github/site-tools/requirements-ci.txt` |

## Approved navigation and branding

The shared primary navigation is Home, Services, Eligibility, Who We Support, Resources, Housing Insights, Contact, Partners, Careers, Community Board, and Privacy Policy. Keep existing section IDs and routes so bookmarks continue to work. The Community Board stays `noindex` and out of the sitemap while it is empty. The visual identity uses Anchor navy (`#00335f`), teal (`#0c747d`), bright teal (`#2fc7bf`), coral (`#f25f4c`), gold (`#e9a93a`), and cream backgrounds. Preserve the existing Anchor logo and image appearance; display WebP derivatives are for the website while original assets remain available for print/PDF source use.

## Housing Insights updates

Edit `housing-insights/housing-insights-data.json` to add, revise, or remove a statistic, progress example, or curated article. Keep the existing field names, include a public HTTPS source URL and a precise geography/reporting period, and set `lastVerified` only after checking the source. For articles, preserve the publication date and write an original short summary. `lastUpdated` is the editorial review date: change it only when the page's content is actually reviewed or updated. The Python builder validates dates and HTTPS links, escapes content, and generates static HTML; it does not fetch or scrape remote sources. Run the normal build and QA commands after editing. Do not add client metrics until they are verified and privacy-reviewed.

## Public business information

`.github/site-tools/public_site_config.json` is the single source for the company name, office and mailing addresses, phone, fax, general email, hours, appointment requirement, hiring status, intake status and holiday dates. The build substitutes its values into the allowlisted HTML and generates future holiday notices from configured dates in Mountain Time. The current configured contact values match the live/recently approved repository baseline; the NPI and remaining company facts were not independently checked against a separate approved company-record document in this task. Confirm changes with the owner before publishing.

## Careers, partners and intake

- Anchor is not currently hiring and is not accepting new employment applications. `careers/index.html` contains the approved announcement. Do not publish an active vacancy, application link, or old job-description PDF while this status remains in effect.
- The Partners page explains landlord/property-manager coordination, housing stability, confidentiality, scope limitations, and future partnership resources.
- New-client inquiries are open. The General Interest Questionnaire is for general inquiries only and must not solicit sensitive health or Medicaid information. Telephone intake remains available through the listed business phone. The Referrals & Forms route offers verified PDF templates (blank consent and Anchor-prefilled optional contact designee referral) and directs people to contact Anchor for secure submission instructions.
- The Community Needs Board has no active requests, is disabled in the config, and is excluded from search indexing until approved content is ready. See `docs/COMMUNITY_BOARD_OPERATIONS.md` before any future listing.
- The original workflow is Step 1 Medicaid Eligibility Consent, then Medicaid review, then Step 2 TSS referral/PA paperwork when Anchor directs the applicant to proceed. The public `secure-paperwork.html` route provides downloadable blank PDFs followed by Step 3, a request for secure submission instructions. Public Jotform dependencies are removed. Do not advertise ordinary email attachments or direct secure email/fax submission until the owner confirms security configuration and the approved workflow. Existing historical signed documents and submissions remain untouched.

## Build, test and publish

GitHub Actions workflow `.github/workflows/static.yml` assembles the allowlisted site, runs the complete responsive/public-site QA suite, and deploys only the verified artifact to GitHub Pages. The former applicant job-description PDF is not included in public output while there are no openings. Pages is configured with `build_type: workflow`. `_config.yml` excludes review and development artifacts if branch/Jekyll mode is ever re-enabled. Do not add broad `git add .` deploy flows or use repository-root Pages publishing.

Run locally from the repository root:

```powershell
python -m pip install -r .github/site-tools/requirements-ci.txt
python .github/site-tools/build_site.py
python .github/site-tools/website_qa.py --root dist/public-site
```

The QA suite checks 11 viewport widths from 320 through 1920 px; route/asset/link integrity; intake and questionnaire pathways; the no-openings Careers status and absence of active application links; date-filtered holiday dates and early closures; Partners; the empty/private Community Board state; mobile menu and Privacy Policy access; console and page errors; accessibility basics; and verified blank PDFs, saved fictional field values, download links, secure instructions, and absence of public Jotform dependencies.

## Release archive and rollback

Approved release source archives are available from GitHub's version-specific tag archive endpoint:

`https://github.com/anchorsupport/anchorsupportservicellc/archive/refs/tags/<release-tag>.zip`

The approved intake inquiry deployment is tagged `release-2026-11-18-intake-inquiries-open`. The prior production baseline is tagged `production-baseline-2026-11-18`. Tag archives retain source references and the files for that exact commit.

To roll back, create a new branch from `main`, revert the release commit (or cherry-pick the desired approved tag content into a new commit), run the same build and QA workflow, and open a reviewed pull request to `main`. Merge only after owner approval and CI success. GitHub Pages then deploys the tested artifact. Verify the live homepage, contact/form link, Careers, Partners, intake and policy routes. Never reset or force-push `main`, and do not rerun an old workflow artifact as a substitute for changing the source branch.

## Persistent visual preview setup

No Cloudflare Pages project or preview URL has been created yet. Once an authorized Cloudflare account administrator connects the repository:

1. In Cloudflare Dashboard, open **Workers & Pages → Create application → Pages → Connect to Git** and authorize the `anchorsupport/anchorsupportservicellc` repository.
2. Name the project `anchorsupportservicellc-review`; set production branch to `main`, Framework preset to **None**, and root directory to `/`.
3. Set build command to `python -m pip install -r .github/site-tools/requirements-ci.txt && python .github/site-tools/build_public_job_description.py && python .github/site-tools/build_site.py`; set build output directory to `dist/public-site`.
4. Set `PYTHON_VERSION=3.12` in Pages environment variables. Enable branch preview deployments for `phase2/partners` and proposed review branches.
5. Do not configure `anchorsupportservice.com` or `www.anchorsupportservice.com` as a Pages custom domain. If preview confidentiality is needed, protect preview deployments with Cloudflare Access; verify every preview URL is protected before sharing. Test only synthetic information and keep unverified signing links out of previews.
6. The Pages project will show the actual `*.pages.dev` URL after first successful deployment. Record that URL and its branch-specific previews in the release report; do not guess a URL before creation.

The current successful production deployment remains on GitHub Pages at `https://anchorsupportservice.com/`; no Cloudflare preview URL is asserted.
