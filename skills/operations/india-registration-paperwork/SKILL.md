---
name: india-registration-paperwork
description: >-
  Help a business owner prepare documents for an Indian government registration or licence
  (food business registration as the worked example): official checklist first, facts
  sheet, declarations for signature, replying to an officer query, safe handling of ID
  documents, status log. The owner signs and submits. Use when the user says "FSSAI
  registration documents", "food licence paperwork", "officer raised a query", "application
  was reverted", "prepare declarations for registration", or "what documents do I need to
  register".
version: 1.0.0
license: MIT
author: claude-skills-store
tags: [operations, india, fssai, registration, compliance, documents]
---

# India Registration Paperwork

## When to use
An owner is applying for, or answering a query on, a registration or licence. This prepares papers; it is not legal advice. Say so once, and send doubtful points to the officer, the helpdesk or a CA.

## Hard rules
- The owner signs, pays and submits. Claude never signs, never places a signature image on a document, never presses Submit or Pay.
- State nothing the owner has not confirmed: products, activity, turnover, dates, addresses, nominee, staff.
- Unknown stays blank and goes on an "owner to confirm" list.

## Step 1: Official checklist first
Get the current document list from the authority's own portal or PDF, for the exact kinds of business chosen. Save it with the date fetched. Do not rely on memory or blog lists. Uploading only the basic set (photo, ID, proof of premises) drew a query asking for category documents.

## Step 2: Facts sheet
One workbook the owner can check in a sitting (layout in `references/templates.md`): details, turnover, products, any blends or made items, document checklist. Mark each value confirmed by whom and when. Kinds of business decide which documents are needed, so settle them first. A repacker, a manufacturer of mixes, a wholesaler and a retailer are different activities.

## Step 3: Cross-check identity papers
Compare name, birth date and address across ID proof, tax registration, address proof and licences. Flag every mismatch to the owner before applying; ask a CA where a record may need correcting. Never silently "fix" a document.

## Step 4: Draft declarations
Use the authority's prescribed format word for word where one exists. Typical set from the food registration example: repacker declaration and undertaking, self-declaration of proprietorship (with a nominee named by the owner), and the hygiene declaration (Annexure I of Schedule 2, referring to Schedule 4) of the Food Safety and Standards licensing regulations. Confirm the current requirement officially.
- Put the application reference number on each.
- Build from a script so a correction regenerates all copies.
- Leave signature and date blank. The owner prints, signs, scans.

## Step 5: Payment and submission (owner does it)
- If payment fails, check the bank and the portal before paying again. In one case the money was not taken and the draft sat under "Incomplete Applications" with a wait notice.
- "Submitted" means seen in the portal's list of submitted and paid applications, with the receipt saved. A user's "it showed success" is logged as reported, not confirmed.
- Note any deadline the portal shows for unpaid drafts.

## Step 6: Answering a query
1. Copy the officer's remark, query text, rule and date into the log exactly.
2. Map each asked item to a file. If the remark is vague, list what was uploaded against the official category list.
3. Prepare the reply: what is attached, numbered, plus "kindly let us know if any other document is required". Give the reason-for-editing text separately.
4. Give an upload table: file, document type to select in the portal, signed or not.
5. Owner reviews and submits.
6. If returned again with the same generic remark, do not guess and resubmit. Have the owner ask the named officer or helpdesk exactly what is missing.

Portal timings seen on the food registration screens (recorded 2026-12-16 and 17; re-check on the official portal): unpaid drafts deleted after 30 days without action; a query unanswered within 30 days rejects the application; decision in 7 days (grant, reject with reasons, or inspection), longer if inspected.

## Step 7: Privacy of ID documents
- Keep ID papers, signature images and signed scans in one local folder outside git and outside anything public or synced for sharing.
- Do not open them unless the task needs it; never paste numbers into chat, logs or commit messages.
- In any copy that will be shared beyond the authority, mask ID numbers (for Aadhaar, the first 8 digits and the virtual ID), customer IDs, balances and QR codes. Edit a copy, never the original or a certified copy.
- Other people's IDs need their consent before being attached.

## Step 8: After approval
Publish the registration number nowhere until the certificate is issued and checked against the application. Diary renewal and any return dates from the certificate.

## Inputs to ask the owner first
- Which registration, which activities, and the turnover they will declare.
- Legal holder of the business and the person to name as nominee, if the form asks.
- Which documents they have, and whether any are already uploaded.
- Portal reference, and any query or deadline already showing.
- Who will print, sign, scan and upload, and by when.

## Common mistakes seen
- Category documents missed on first submission.
- Same vague query returned after resubmission.
- Treating a success screen as proof of payment.
- Name and birth date differing between identity papers.
- Declaration left unsigned while the rest was ready.
- Photo asked for (unit front with signboard) not arranged early.

## Output
Checklist with source and date, facts workbook, unsigned declarations (.docx), reply text and upload table, status log, list of what the owner must confirm or do.

## Related Skills
`compliance-check`, `compliance-tracking`, `process-doc`, `office-files-playbook`, `quality-gate`
