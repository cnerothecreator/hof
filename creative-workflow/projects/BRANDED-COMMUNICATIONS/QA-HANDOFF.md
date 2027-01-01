# CORRESPONDENT v1.0 — implementation and review handoff

Date: 2027-01-01. Owner: THE CREATIVE, CORRESPONDENT; audit: PROOF-equivalent separate reviewer. Public-safe records only.

## Evidence
- BAOBAB master shell independently compared to the actual previously sent private HTML: prefix and suffix match after replacing masthead, headline, subtitle and body. Original horizontal WebP and email PNG are byte-identical to the prior supplied and sent renditions. No private body or recipient data included.
- MSL Pro logo isolated company asset; preserved exact source SVG and embedded 764×504 PNG. Email-specific MSL Pro shell is a new candidate and must receive OWNER visual approval before first use.
- Local renderer tests: two brands, CID and template tokens, asset headers, HTML escaping, rejection of unresolved placeholders. Independent reviewer identified a lowercase/unmatched-placeholder gap; fixed with rejection of any double-brace delimiters and regression cases. SVG trailing newline removed to preserve original bytes.
- Original BAOBAB WebP SHA-256: 8741edc45d81ee2ab1c13cb434ca75724bc59d5b5ffef7d1e75df0c069ce8b3f. BAOBAB PNG SHA-256: 5f2bda83f1b94b4e5360cd261c66ba5c0182317572b2884d84a6983161708c4d. Company PNG SHA-256: a0a1db1e17a32416c55a7f8e303182101fa931b679fdbe1ade3521419f18dd1f.
- No email send or publication executed during setup. No sensitive contacts, personal messages, private signature or strategic disclosures committed. No claim of email client/device rendering tests; inspect actual preview at first use. No social graphic layout approved yet.

**Review status:** independent source/asset checks PASS; overall PARTIAL until email-client rendering and MSL Pro candidate visual approval. Fixes above require exact-version review before merge. **Next:** PROOF reviews PR and OWNER approves merge/first-use preview; CORRESPONDENT handles each message as a private scoped draft/send workflow.
