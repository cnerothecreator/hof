# Reusable Editorial Design System

**Status:** Initial working standard — 2026-12-30  
**Scope:** Cross-brand editorial graphics, single-image social posts and carousels.  
**Authority:** The user's latest direction and each brand's approved brand profile override generic defaults.  
**Purpose:** Give HOF a reusable creative-design method that can be applied to different brands without transferring one brand's identity to another.

## 1. System architecture

Separate shared creative intelligence from brand-specific identity.

- **Shared system:** design principles, research, typography craft, layout, image direction, prompt construction, production, review and agent handoffs.
- **Brand profile:** approved colours, typefaces, logo rules, voice, audience, positioning, content pillars, visual references and platform requirements.
- **Campaign brief:** one topic, audience, message, format, narrative and call to action.

Never assume MSL Pro's colours, philosophy, fonts or visual motifs apply to another brand. Load the correct brand profile before every production.

## 2. Design principles

1. **One dominant idea:** each static post communicates one primary message.
2. **Clear hierarchy:** the viewer should identify the headline before supporting information.
3. **Deliberate negative space:** whitespace is a compositional element, not unused space.
4. **Controlled palette:** use only the active brand's approved colour tokens. A single dominant background colour is preferred for the MSL Pro editorial direction.
5. **Typographic discipline:** use a documented type family, limited weights, consistent scale, line-height and letter-spacing. Do not guess a brand's actual font.
6. **Grid and alignment:** define margins, columns, baseline relationships and repeatable placement zones.
7. **Image purpose:** every photograph or illustration must reinforce the message, not merely decorate the canvas.
8. **Readable contrast:** text remains legible at normal mobile-feed size.
9. **Consistency with variation:** preserve the system while varying composition where the message requires it.
10. **Evidence and review:** distinguish verified brand specifications from provisional proposals; inspect every output before approval.

## 3. Typography specification

Before production, inspect official brand assets, website CSS, supplied font files and Figma styles. Record:
- family and source/licence;
- available weights;
- display, headline, subheading, body and micro-label styles;
- font sizes and line heights by canvas;
- letter spacing and text-case rules;
- maximum line length and headline width;
- alignment and safe-area rules.

Until inspected, use role descriptions such as display-bold or body-regular rather than declaring a specific font as brand-approved.

## 4. Colour specification

Each brand profile must define exact HEX/RGB values, semantic roles, approved combinations and contrast rules. Never infer exact HEX values from a screenshot or memory. For MSL Pro, the known identity direction is obsidian black, gold and white; exact production tokens remain to be verified from live brand assets.

## 5. Image direction

- Prefer believable, editorial-quality photography when the subject is a real person or real-world situation.
- Specify subject, environment, action, framing, lens perspective, light, mood, wardrobe/context and negative constraints.
- Avoid generic stock-photo staging, synthetic anatomy, decorative clutter and culturally inaccurate shorthand.
- Keep image generation separate from final typesetting. Add important headlines, logos and small copy in Figma or another deterministic layout tool, not inside the image generator.
- Maintain subject identity across a sequence only when continuity is required.
- Do not invent endorsements, relationships, achievements or documentary facts.

## 6. Static post and carousel distinction

**Static post:** one canvas, one central idea, one focal visual, one headline hierarchy and optional restrained brand marker.

**Carousel:** a sequence of connected canvases. Each slide advances one part of the argument. Use a consistent grid, title zone, margins and brand markers; vary imagery and composition only to improve the story. The first slide earns attention; the final slide delivers a conclusion or CTA.

Do not use carousel conventions to overcrowd a single post.

## 7. Standard workflow

1. Intake: identify brand, audience, platform, format and objective.
2. Brand load: retrieve the correct brand profile and approved assets.
3. Research: verify factual claims and collect relevant visual references.
4. Editorial thesis: define one central message and intended audience takeaway.
5. Art direction: choose visual metaphor, composition, colour treatment and image style.
6. Prompt design: write generator-ready prompts with explicit constraints.
7. Asset generation: generate visual assets; preserve outputs and prompt versions.
8. Layout: assemble typography and brand elements using reusable Figma styles/components.
9. QA: review message, facts, type, colour, spacing, crop, contrast, realism and brand fit.
10. Approval: the user is final creative authority. Do not publish or mark approved without explicit approval.

## 8. Required production record

For every deliverable preserve:
- brand and campaign;
- source thought / raw idea;
- approved thesis and copy;
- research sources and factual checks;
- design reference IDs/URLs and what was learned;
- prompt versions and generator;
- generated asset references;
- Figma file/frame or final export reference;
- QA findings;
- status: Proposal, In progress, Review, Approved, Published, Superseded;
- owner, date and next action.

## 9. QA checklist

- [ ] Correct brand profile loaded.
- [ ] One clear message and audience takeaway.
- [ ] Claims verified or clearly framed as opinion/metaphor.
- [ ] Approved colours only; exact tokens verified.
- [ ] Correct typeface and styles; no guessed font claims.
- [ ] Headline readable on a phone without zooming.
- [ ] Clear hierarchy, alignment, spacing and safe margins.
- [ ] Image supports the idea and looks credible.
- [ ] Logo and brand marker follow clear-space rules.
- [ ] No misspellings, clipping, awkward line breaks or accidental artefacts.
- [ ] Output reviewed at feed size and full resolution.
- [ ] User approval recorded before publication.

## 10. External skill research policy

Public GitHub skills are research inputs, not automatically adopted authority. Read the full relevant skill, inspect examples, check maintenance and licence, record its useful principles, limitations and provenance, and independently express the method. Do not copy proprietary wording or assets into a commercial system without permission.

Initial reference: `purvanshi/design-skills` (LICA Design Skills), especially `skills/design-instagram-posts.md`. Its useful guidance includes mobile-first readability, one idea per carousel slide, repeated grid/title zones, a strong opening hook, final CTA and a visual-consistency critique. Repository: https://github.com/purvanshi/design-skills

## 11. Brand isolation rule

A new brand starts with a new brand profile. Reuse the workflow and quality standards, not the previous brand's colours, typography, voice, imagery or philosophy. THE CREATIVE coordinates; the relevant brand profile controls the output.
