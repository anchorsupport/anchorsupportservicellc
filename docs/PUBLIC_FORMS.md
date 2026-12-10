# Public referral forms

The existing `/secure-paperwork.html` route now presents Referrals & Forms. Public PDFs live in `forms/` and enter production only through the explicit site-builder allowlist. The site receives no completed forms or uploaded data.

## Reviewed sources, December 9, 2026

- Anchor Medicaid Eligibility Verification Consent: the owner-approved newly prepared fillable PDF at https://drive.google.com/file/d/1-8KHfLC6nL6lv1aozIYxVfbNz9vLYYZh/view. Original SHA-256: `d2b4d2bb9e0ba26cdf1008b3e6f9e235fb284f8592edd1862780f7a44c8e401f`.
- Montana TSS Referral Form: https://www.dphhs.mt.gov/assets/BHDD/SubstanceAbuse/FinalReferralNewForm.pdf. The current official document displays `Updated 9/21/2026` on all four pages. Preserve its official wording, required fields, and signature requirements. The official PDF contains Mountain Pacific contact details and its own warning about secure email; those remain unmodified.

The unprefilled copies from WEB-023 remove embedded content credentials/accessibility reports, associated-file references, extra metadata, and previous incremental file history. All five pages were visually inspected; public copies rendered pixel-for-pixel identically to their sources. No completed client document was accessed or copied. The prohibited prefilled referral was not used.

## Verification

- Consent: 1 page, 18 fields and 18 visible widgets; all values/defaults blank, all 3 expiration choices unselected. Fifteen text fields and three checkboxes saved and reopened successfully in fictional local tests. Client and staff signature lines are preserved as printed lines; use an approved signing method or print and sign.
- State referral: 4 pages, 82 canonical fields and 87 visible widgets; all values/defaults blank, all eligibility, diagnosis, referral-source, and correspondence choices unselected. Thirty-six text fields and 41 button fields saved and reopened successfully in fictional local tests. Five digital signature fields remain blank and intact; no signature was fabricated or submitted. Actual referrer and agency fields remain editable.
- Reviewed page content, field values/defaults/appearance states, widget visibility, annotations, metadata, attachments, and file history. No client-identifying content, completed signatures, embedded files, form submission scripts, or upload actions are in the public copies. Test copies are temporary and never published.
- The approved consent's font alias causes pypdf to use its standard Helvetica fallback while writing fictional test appearances; saved values and rendered test text were verified. No source page or substantive form content was changed.

Run `python .github/site-tools/build_site.py` and `python .github/site-tools/website_qa.py --root dist/public-site`. The suite includes `forms_qa.py`: reviewed-byte hashes, blank-field/default checks, widget visibility, attachment/action/history checks, state revision/signature checks, and temporary fictional save/reopen checks. Download routes and secure-instruction mailto content are checked through the local website.

## Replacing a template

Retrieve only the approved blank source, inspect every page and the PDF internals again, and test fill/save behavior. Do not import a previously completed form, prefill diagnoses or choices, or prefill the referral source with Anchor. Preserve required signatures and official language. Update the reviewed hash in `forms_qa.py` only after the replacement passes privacy and visual review; update the source date on the page and this record. Run the complete build and QA before normal PR review.

The generic email action requests instructions only. Completed forms must not be attached to ordinary email. Owner confirmation of security configuration and the approved workflow is required before advertising direct secure email or fax submission. The existing general phone, email, and fax contact details remain business information; they do not constitute approval to transmit confidential forms.


## WEB-023A Anchor-prefilled referral

`forms/anchor-tss-referral-fillable.pdf` derives from the same current official September 21, 2026 revision, fetched again from DPHHS on December 9, 2026. The fetched source SHA-256 is `9b4e235caf0bf1c0b567b78ab57cd56b7ba6b35067fcdbd2c37a8d0cd3fed024`; its rendered pages match the reviewed blank template.

Only four optional Contact Designee fields contain values: Anchor Support Service LLC; (406) 219-7035; info@anchorsupportservice.com; 3010 Santa Fe Ct, Suite 208, Missoula, MT 59808. All four remain editable. Street, suite, city, state, and ZIP were checked against company records during WEB-024 on December 10, 2026. Only the verified public address is retained here; private source correspondence is not copied into the repository. The office ZIP is 59808, independently verified from company correspondence rather than inferred from the PO Box address.

All 41 selection fields, all client/clinical/eligibility/referrer fields, and all five signature fields remain blank. In particular, correspondence authorization is unchecked; prefilled contact information grants no permission. The website explicitly states this. The original official state form remains available through a secondary external link; the prior blank local URL is retained for bookmarks.

All 82 canonical fields and 87 visible, printable widgets are preserved. The four contact fields use an 8-point font within their original rectangles for readable printing. Official page content streams are unchanged; pages 2-4 remain pixel-identical to the blank official template. The field save/reopen checks overwrite all 36 text and 41 button fields only in temporary fictional files, proving that the prefilled fields remain editable and values persist. Five signature fields are preserved without fabricated signatures. Both offered PDFs were rendered and inspected for printing; private flattened print proofs retain the visible form text and contact details. Electronic signature behavior depends on the user's PDF signing application; printed signing remains available.

Metadata, all field values/defaults, widgets, annotations, embedded files, scripts/actions, and incremental history were inspected again. The only non-empty form values are the four approved Anchor contact fields. No client data or previous completed referral was used. Source attachments and extra metadata remain removed. Reviewed hashes in `forms_qa.py` prevent silent replacement of these public copies.
