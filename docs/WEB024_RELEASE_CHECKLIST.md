# WEB-024 final release checklist

Prepared December 10, 2026 for PR #4. Production remains on `main`; do not merge or deploy until the owner explicitly authorizes this release. Owner confirmation to retain Suite 208 is address confirmation only.

## Verified public business details

- Anchor Support Service LLC: 3010 Santa Fe Ct, Suite 208, Missoula, MT 59808.
- Office visits remain by appointment only; normal hours remain Monday-Friday, 8 AM-5 PM.
- General email: info@anchorsupportservice.com; public phone: (406) 219-7035; public fax: (406) 540-7982.
- Company correspondence and the office provider's December summary establish the street, suite and ZIP. Company correspondence confirms the public email, phone and fax. The owner expressly confirmed retaining Suite 208 for this release on December 10, 2026. Private correspondence and business arrangements are not copied into this repository.
- Office ZIP is independently verified; the separate PO Box mailing address is unchanged.

## Review of the original 39 changed files

| File | Review outcome |
| --- | --- |
| `.github/site-tools/build_housing_insights.py` | Shared token handling reviewed; data sources and statistics unchanged. |
| `.github/site-tools/build_site.py` | Explicit allowlist, escaped token rendering, holiday filtering, empty board and approved staff gates reviewed. |
| `.github/site-tools/forms_qa.py` | Reviewed PDF hashes, allowed public prefills, blank values/defaults, printable widgets, unchecked choices, signatures and fictional save/reopen tests. |
| `.github/site-tools/public_site_config.json` | Verified public contacts and office ZIP; intake open, hiring closed, board disabled, staff list empty. |
| `.github/site-tools/requirements-ci.txt` | Only open-source PDF QA dependency added; no hosted service. |
| `.github/site-tools/website_qa.py` | Responsive, links, privacy, forms, Careers, intake, holidays and board coverage reviewed; no checks removed to bypass failures. |
| `.gitignore` | Generated build and Python cache excluded. |
| `404.html` | Brand, navigation, home/contact recovery and office display preserved. |
| `README.md` | Public routes and current forms workflow documented. |
| `careers/index.html` | Closed hiring announcement preserved; no active application route or JobPosting. |
| `community-board/index.html` | Staff-controlled empty state; no posts, accounts, payments or client information. |
| `docs/COMMUNITY_BOARD_OPERATIONS.md` | Owner/staff publication gate and content restrictions preserved. |
| `docs/PUBLIC_FORMS.md` | Approved public template provenance, field/print/privacy verification and maintenance reviewed. |
| `docs/WEBSITE_MASTER.md` | Existing source map, Pages production and review/rollback instructions reviewed. |
| `docs/reviews/web-022/README.md` | Dated historical review artifacts; excluded from public output. Intake captures predate WEB-023. |
| `docs/reviews/web-022/careers-desktop.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/careers-mobile.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/community-board-desktop.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/community-board-mobile.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/home-desktop.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/home-mobile.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/housing-insights-desktop.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/housing-insights-mobile.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/partners-desktop.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/partners-mobile.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/privacy-policy-desktop.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/privacy-policy-mobile.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/secure-paperwork-desktop.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `docs/reviews/web-022/secure-paperwork-mobile.png` | Historical public-page screenshot inspected, PNG has no extra metadata; excluded from Pages allowlist. Not a current production screenshot. |
| `forms/anchor-medicaid-verification-consent.pdf` | 18 blank fields; fill/save/reopen/print and PDF privacy inspection passed. |
| `forms/anchor-tss-referral-fillable.pdf` | 82 fields, 87 widgets; only four approved editable designee values, including verified ZIP; all 41 choices unchecked, five signatures blank. |
| `forms/montana-tss-referral.pdf` | Original blank local route preserved; official revision and 82 fields verified. |
| `housing-insights/page-template.html` | Shared contacts/navigation updated; statistics, sourced articles and limitations preserved. |
| `index.html` | Client-centered services, Goal 189/HEART caveats, open inquiries, closed hiring, questionnaire, team, contacts and holidays reviewed. |
| `partners/index.html` | Landlord/tenant support, legal limits, confidentiality and conditional assistance retained. |
| `policy.html` | Rendered legal article matches production wording; contact formatting and shared navigation only. |
| `secure-paperwork.html` | Both downloads, original state link, sequencing, member authorization and secure-return warnings reviewed. |
| `sitemap.xml` | Existing indexed routes preserved; empty board and referral route remain excluded. |
| `styles.css` | Existing brand and responsive layout retained; visible-content fix, cards and unused embed CSS removal reviewed. |

The release adds this checklist as a 40th changed file. The contact/ZIP corrections are confined to the existing site configuration, business address metadata, reviewed referral PDF/hash, and its maintenance record.

## Acceptance and security checks

- Run the existing allowlisted build and complete QA suite. Preserve all WEB-021/022/023/023A functionality: open inquiries, questionnaire, closed Careers, Partners, Housing Insights, team founder/profile gate, empty Community Board, privacy and intake sequence.
- The original state form revision is September 21, 2026. Consent has 18 fields; referral has 82 fields, including five blank signature fields. All 41 selections, including correspondence permissions, remain unchecked. Only four optional Anchor designee fields are prefilled, all editable. Fictional save/reopen checks cover all non-signature fields. Rendered print proofs retain form text, signature spaces and contact details; no physical printer or real signature is used in QA.
- No client information, hidden widgets, embedded files, scripts/submission actions or previous incremental history is in the public PDFs. Hash review prevents unreviewed replacements.
- No public Jotform dependency, local form, upload input, iframe or PHI submission endpoint exists. The Google questionnaire remains for general inquiries only. The generic mailto requests instructions and contains no sensitive data. Ordinary email attachments are not an authorized confidential-submission workflow.
- Production infrastructure remains GitHub Pages, `build_type: workflow`, custom domain anchorsupportservice.com, `.github/workflows/static.yml`. The workflow deploys only after QA and only from main. No Azure resource definitions/provisioning, backend, new paid service or framework is introduced. Existing WaiverTrack route/application and authentication remain unchanged.
- Privacy legal article and closed Careers copy match the existing production baseline after rendering and phone-format normalization. Existing anchor IDs are preserved. Development documents, review captures and configuration are excluded from the public-site artifact.

## Final merge gate

1. Record explicit owner authorization for PR #4 and the exact approved head commit.
2. Re-read PR #4 head/base, mergeability and required checks. The successful run must cover the final head after the ZIP correction; run 48340005173 covers the earlier 12088f8 commit only.
3. Confirm main has not moved unexpectedly; preserve the previous production commit for rollback. If new changes require integration, rerun QA and CI before merging. Respect branch protection; never force-push.
4. Merge PR #4 through the existing GitHub workflow only after authorization and passing checks. Record the resulting main/production commit.

## Production verification after authorized merge

1. Confirm the exact main commit's `Build and QA public site` and `Deploy verified site` jobs succeed in GitHub Actions. Record the run URL.
2. Open homepage, Careers, Partners, Housing Insights, Community Board, Referrals & Forms, Privacy Policy and the legacy privacy alias on desktop and mobile. Verify navigation, founder image, company branding, Suite 208/59808, appointment notice and public contact links.
3. Confirm inquiries are open, hiring is closed, questionnaire links remain available with privacy warnings, holiday closures and 1 PM December 24/31 early closures remain correct, and the board is empty with noindex.
4. Fetch both production PDFs below. Require HTTP 200, PDF content and matching reviewed SHA-256 bytes; rerun field/privacy checks on those downloaded bytes. Verify the original official state secondary link. Do not enter real client data or send actual forms.
5. Confirm four editable Anchor contact prefills and all correspondence/eligibility choices unchecked. Verify download/save behavior and printable appearance. Confirm secure instructions and financial-assistance boundaries remain visible; no Jotform/upload route appears.
6. If deployment fails or content is stale, report it and investigate. Do not claim publication from a push/build alone. If release regression requires restoration, use the existing reviewed revert/rollback procedure and CI; retain later history.

Production download targets (not live until the authorized deployment is verified):

- https://anchorsupportservice.com/forms/anchor-medicaid-verification-consent.pdf
- https://anchorsupportservice.com/forms/anchor-tss-referral-fillable.pdf

Record the approved head, merge/production SHA, successful Actions URL and observed live results in the release report. No merge or deployment is authorized by this checklist.
