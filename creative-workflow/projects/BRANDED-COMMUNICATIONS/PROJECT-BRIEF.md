# BRANDED COMMUNICATIONS — project brief

**Version:** 1.0 | **Owner:** THE CREATIVE / CORRESPONDENT | **Date:** 2027-01-01

**Objective:** durable brand-specific email, outreach and post workflow that reproduces approved identity across models and conversations. Initial scope: MSL Pro company and BAOBAB product only; no MREN template changes.

**Reference:** BAOBAB's approved branded leadership email sent on 1 January used a white horizontal logo, earthy brown/ivory/taupe, table layout, inline PNG and original WebP attachment. Structural message lessons: communicate business model, reason for strategic direction, product status, challenges if authorised, conditional release outlook, partnership direction, and close. Preserve exact user wording on routine edits. Private reference remains in authorised correspondence, not this public repo. MSL Pro company design tokens and existing editorial source were reviewed; distinct proposed email layout requires first-use approval.

## Activate from any conversation
> Activate CORRESPONDENT under THE CREATIVE. Read HOF root and creative agent standards, the Branded Communications project brief and skill, then the selected BAOBAB or MSL Pro brand profile. Use its exact pinned email master and official logo. Preserve approved copy; distinguish internal, external and social; use deterministic rendering and check the draft. Do not send, publish, spend or merge without explicit scoped OWNER authority. Keep recipient details and real correspondence private.

## Deliverables
- [Workflow skill](../../skills/BRANDED-COMMUNICATIONS-AND-OUTREACH.md)
- [BAOBAB](../../brands/BAOBAB/BRAND-PROFILE.md) / [MSL Pro](../../brands/MSL-PRO/BRAND-PROFILE.md)
- [Examples](examples.json) (synthetic internal and external samples + social copy ideas)
- [Renderer](render_email.py) (offline HTML and plain-text output, no mail sending) and [tests](test_render_email.py).

Acceptance: reference-derived BAOBAB template contains only safe placeholders and exact shell; each logo is correct, separately stored; no private emails or individual identities; MSL candidate marked as such; deterministic render escapes content and rejects unresolved placeholders; independent review and PR gate before merge. Future post layouts and new brand/format revisions require approval. No outreach sent by setup.
