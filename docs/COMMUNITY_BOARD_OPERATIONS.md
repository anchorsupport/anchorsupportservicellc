# Community Needs Board operating guide

The public page is `/community-board/`. Its source template is `community-board/index.html`; listing data and the publication switch are in `.github/site-tools/public_site_config.json`. `.github/site-tools/build_site.py` generates the page into the allowlisted `dist/public-site/community-board/` directory. Do not edit build output.

## Publication gate

The board is intentionally empty and disabled (`community_board_enabled: false`, `community_board_listings: []`). Do not turn it on until the owner approves written operating procedures and each specific request. A public listing requires both `approved: true` and `published_by_staff: true`; build validation rejects missing approvals and unsafe contact/payment fields. The approval fields are a publishing safeguard, not a substitute for human review. When the first approved request is published, the build changes the page to `index, follow` and adds it to the sitemap. When all items expire or are removed, the page returns to `noindex, follow` and drops out of the sitemap.

## Add or update a listing

After the publication gate is approved, add one object to `community_board_listings` using only these fields:

```json
{
  "title": "General item request",
  "category": "Household item",
  "description": "A brief, non-identifying description of the essential item requested.",
  "date_posted": "YYYY-MM-DD",
  "expires": "YYYY-MM-DD",
  "status": "Requested",
  "approved": true,
  "published_by_staff": true
}
```

Allowed statuses are `Requested`, `Coordinating`, and `Fulfilled`. `expires` is optional; expired listings are omitted during the build. To update a request, revise its general description, status, or dates and repeat owner and staff review. To expire or remove a request, delete it from the configuration (or set an approved expiration date in the past). Run the full build and QA suite and obtain the normal release review before publication.

## Content and privacy rules

- Staff alone add, edit, approve, and remove listings. There are no public posts, accounts, or comments.
- Describe only a general item need. Never include client names, initials, photos, contact details, health information, housing details that could identify someone, case numbers, or other personal data.
- Do not solicit or publish money, payment details, fundraising requests, or tax-deductibility claims.
- Do not publish contributor contact information. Direct item offers to Anchor's general contact route; do not facilitate direct client-to-contributor contact.
- Do not promise that an item will be provided or distributed. Anchor staff coordinate offers and decide whether a match is appropriate.
- Do not put client or contributor records in this repository or public configuration.

## Reusable staff profiles

The homepage's `#team` section has an empty `#staff-profiles` mount and the build has a reusable, escaped profile-card renderer. No profile is published unless `approved_staff_profiles` contains a complete reviewed biography and `approved: true`. Wait for each staff member's approved submission and permission before adding a name, photo, role details, or biography. Katie Mitchell and Tonya Chaussee can use the same component after their submissions are approved; do not publish placeholders.
