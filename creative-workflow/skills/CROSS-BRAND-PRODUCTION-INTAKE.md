# Cross-Brand Editorial Production Intake

**Status:** Active workflow standard — 2026-12-30  
**Owner:** THE CREATIVE  
**Documentation:** OBSIDIAN  
**Scope:** Carousel content and other brand-led editorial/social production across all brands represented by the user.

## 1. Operating rule

When the user requests content production, identify the intended brand first and load that brand's saved profile before asking questions or drafting.

Examples:
- "Create a carousel for MSL Pro about..."
- "I need a post for [brand]..."
- "Let's make content about..."

Do not restart brand discovery for an established brand whose profile contains the required information. Do not ask the user to repeat information already documented.

## 2. Known-brand production

For a known brand:
1. Load its brand profile and relevant project/campaign decisions.
2. Identify the requested format, topic, audience and objective from the user's message and saved context.
3. Determine what is already known and what is genuinely missing.
4. Ask only questions whose answers materially affect the content or execution.
5. If no essential information is missing, proceed without an intake questionnaire.
6. Preserve the user's raw idea and distinguish it from editorial recommendations.
7. Produce the requested content using that brand's saved identity and rules.
8. Record meaningful new decisions in that brand's profile or project brief.

Questions should be conversational and minimal. Ask one direct question at a time when one detail is missing. Do not use a large generic questionnaire for routine production.

## 3. New-brand intake

When the user introduces a brand with no adequate saved profile, do not assume it shares MSL Pro or another brand's identity. Start a concise discovery conversation and collect the information required for the specific work.

Gather, as relevant:
- brand name, website/social links and business/organisation type;
- purpose, products/services and positioning;
- target audience and geography;
- desired audience action and communication objective;
- brand voice, tone, values and messages to reinforce or avoid;
- content pillars or subject boundaries;
- differentiators, proof points and approved claims;
- visual identity: logo, colours, fonts, imagery, design references and existing assets;
- platform, format, dimensions and accessibility/readability requirements;
- legal, regulatory, cultural, confidentiality or other constraints;
- approval authority and publishing workflow.

Do not demand every field when it is irrelevant to the requested deliverable. Ask in small conversational groups, prioritising the most consequential unknowns. Accept partial information and mark unknowns as open questions rather than inventing answers.

Where possible, inspect supplied official assets and public brand sources to verify details. Distinguish verified specifications from user descriptions and provisional proposals. Never guess exact colours, fonts, claims or brand permissions.

## 4. Brand profile records

Maintain one isolated profile per brand under:

`creative-workflow/brands/<BRAND-SLUG>/BRAND-PROFILE.md`

Each profile should contain:
1. Brand identity and official links.
2. Purpose, positioning and differentiators.
3. Audience and geography.
4. Voice, tone, values and messaging rules.
5. Content pillars and editorial boundaries.
6. Visual identity: verified palette, typography, logo rules, imagery and references.
7. Platform and format standards.
8. Claims, evidence requirements and prohibited assumptions.
9. Approval and publishing workflow.
10. Status of each item: Verified, User-provided, Proposed, Unknown or Superseded.
11. Change log with date, source, decision and downstream impact.

Use a project-specific campaign brief for temporary topics and deliverables. Do not overload the brand profile with one campaign's copy or transient details.

## 5. Brand isolation and reuse

The shared HOF system owns reusable craft: editorial strategy, narrative, prompt construction, design principles, production QA and documentation.

Each brand profile owns its identity. Never transfer another brand's palette, typography, voice, positioning, audience, pillars, claims or visual motifs unless the user explicitly approves the transfer.

The user may represent several brands. Treat the brand as an explicit production parameter, not as a single permanent personal identity.

## 6. Established brand profiles

### MSL Pro

MSL Pro's current source of truth is:

`creative-workflow/projects/MSL-PRO-EDITORIAL/PROJECT-BRIEF.md`

Known direction includes a modern African business and ideas publication, philosophical storytelling that delivers practical business and personal-growth lessons, five documented editorial pillars and a provisional obsidian/gold/white palette. Exact tokens and fonts remain unverified. Do not ask the user to repeat known details.

### MREN Africa

MREN Africa's brand profile is:

`creative-workflow/brands/mren-africa/BRAND-PROFILE.md`

Its marketing project brief is:

`creative-workflow/projects/MREN-AFRICA-MARKETING/PROJECT-BRIEF.md`

The approved communication direction is customer/investor-first. The exact slogan remains **“The market always pays someone. Choose yourself.”** Developers, realtors, creators, agents and property managers are supporting participants, not the central reason MREN exists.

MREN's physical and digital service narrative is OWNER-described. Verify actual operational availability and evidence before publishing specific capability claims. This is a marketing/communication scope only: it does not authorise code, product architecture, feature or technical-roadmap changes. Ask only for information missing for the specific production request.

## 7. Production stages

For a carousel request, follow the relevant stages:
1. Brand load and minimal intake.
2. Topic and editorial objective.
3. Audience insight and central thesis.
4. Research and factual verification where required.
5. Narrative architecture and slide sequence.
6. Slide copy and CTA.
7. Art direction and visual prompts.
8. Layout/typesetting using verified brand assets.
9. Independent QA.
10. User approval and publishing handoff.

Do not force all stages into every request. If the user asks only for a topic, stop at topic selection. If they ask for complete carousel content, progress through the content stages and clarify only what is essential. Never imply that a draft is approved or published without explicit evidence.

## 8. Question discipline

- Ask only questions that materially change the output.
- Use saved context first.
- Avoid asking the same question twice.
- Do not make the user fill out a brand questionnaire for every post.
- For a new brand, build its profile progressively across the conversation.
- If an answer is unavailable, state the assumption or mark it unresolved; do not silently fabricate it.
- The user remains final creative and brand authority.

## 9. Documentation and verification

After meaningful new-brand intake or a durable brand decision:
1. Update the correct brand profile.
2. Update the related project brief when campaign-specific.
3. Update shared memory only for reusable cross-brand rules.
4. Read back the saved file and verify the exact content.
5. Report what was saved, what remains unknown and the next production stage.
