# Editorial Carousel Design and Prompting Skill

**Status:** Active shared production skill — 2026-12-30  
**Owner:** THE CREATIVE  
**Specialists:** ATLAS, FRAMEWORK, TYPESET, PROOF  
**Documentation:** OBSIDIAN  
**Scope:** Cross-brand carousel art direction, prompt construction, layout and QA. Brand identity remains isolated in each brand profile.

## 1. Purpose

Translate an approved carousel narrative into a coherent visual publication system. The goal is not to make seven individually attractive graphics; it is to make one editorial object whose slides have a recognisable visual identity and whose visual progression supports the story.

## 2. Required inputs

Before writing prompts, load:
- the brand's approved profile and official assets, including the exact logo/reference files the user will attach or supply;
- approved topic, thesis, audience, slide copy and CTA;
- platform and canvas dimensions;
- selected visual references and what the user likes about them;
- the image-generation and final-layout tools available.

Do not reopen an approved topic or copy decision. Flag unresolved wording separately; do not silently rewrite it.

## 3. Research method

1. Inspect relevant internal HOF skills and the active brand/campaign brief.
2. Research public design skills and examples, prioritising original GitHub repositories with inspectable source files.
3. Read full relevant skill files, not just search snippets.
4. Extract principles, not copied prompt wording or identity assets.
5. Record provenance, useful lessons, limitations and what is rejected.
6. Treat unsourced performance statistics in public prompt libraries as unverified. Never import engagement percentages as design facts.
7. Verify the actual brand's logo, CSS, font files and official brand guide before declaring exact tokens. A visual reference can guide a proposal but cannot establish HEX values or font names.

## 4. Narrative-to-visual mapping

For every slide, specify:
- narrative job and emotional beat;
- exact approved headline and supporting copy;
- visual concept/metaphor;
- focal subject or object;
- composition and hierarchy;
- type-safe area;
- relationship to the previous and next slide;
- persistent system elements and permitted variation.

Every slide must advance the story. Avoid repeating the same layout seven times, but preserve the same underlying grid, type hierarchy, palette, approved logo/numeral system and image treatment. Analyse a reference set as a body of work before extracting rules: separate recurring patterns from one-off experiments, and record frequency/evidence rather than treating every observed feature as universal.

## 5. Three-direction exploration

When requested, create three distinct visual treatments per slide. The alternatives should vary the visual mechanism, not the brand identity. Useful families include:
- **A — Typographic/editorial:** type scale, negative space, rules, numbering, crop and asymmetry carry the idea.
- **B — Human/documentary:** credible human subject, real environment, natural gesture and editorial photography carry the idea.
- **C — Conceptual/still-life:** a precise physical metaphor, architectural form or object arrangement carries the idea.

Do not force all three families onto every story if a slide's meaning requires a different treatment. Each direction must still belong to the same campaign system.

## 5.1 Reference strategist analysis — method extraction

When a user supplies a strategist's body of work, study the complete set rather than copying the first attractive poster. Inspect each image, create a contact sheet, catalogue its idea/hook/message structure/visual mechanism/CTA, and distinguish repeated patterns from exceptions. Analyse content strategy and visual grammar separately, then explain how they work together. Record evidence and frequency; do not attribute a tactic to the strategist without image-level support. Extract transferable craft, not their brand identity, wording, logo, palette or signature assets.

A provisional MSL Pro study based on an earlier review of 31 images is recorded at `projects/MSL-PRO-EDITORIAL/STRATEGIST-REFERENCE-STUDY.md`. Its high-level observations are not a substitute for a fresh image-by-image audit: the original source set is not currently available in the active working context. The user-selected architectural-perspective reference remains a separate MSL Pro preference, not a proven feature of the strategist's work.

## 6. Prompt architecture

Each prompt must be self-contained and include:
1. canvas and orientation;
2. brand/campaign art direction and palette roles;
3. exact copy, quoted and marked verbatim;
4. visual idea and focal point;
5. layout, hierarchy, margins and negative space;
6. typography role descriptions only where the actual typeface is unverified;
7. lighting/material/photographic direction where relevant;
8. only the persistent brand mark and numbering elements explicitly approved for the campaign; never assume a carousel name, category/series label, slide-title label, masthead or footer counter;
9. legibility, text-integrity and production constraints.

Do not use vague quality adjectives as a substitute for composition. Explain where the headline, image, supplied logo and approved numeral sit and how they relate.

## 7. Generator vs final layout

Image generation may explore or produce visual plates and layout prototypes. For publication-quality output, keep final typography, logos, small labels and precise repeated elements editable in Figma or another deterministic layout tool whenever possible. If the user explicitly wants a complete generated slide, preserve the exact copy and inspect every character; treat any text-rendering defect as a failed output, not as acceptable approximation.

Never invent, redraw, approximate or typeset a substitute logo. When the user supplies or attaches an official logo, use that exact asset as the sole brand mark, preserve its artwork, proportions and colours, and place it consistently without adding a duplicate text masthead. Do not add a campaign/series name, slide-title label or footer counter unless explicitly requested. Retain only numbering or oversized numeral graphics the user has approved. Do not invent a font, exact brand colour or typographic token. Use role labels such as display-bold and text-regular until verified.

## 8. Carousel continuity

- One master canvas and grid for all slides.
- Consistent outer margins and a clear type-safe area; do not assume a title zone, footer zone or progress indicator unless the specific campaign requires and the user approves it.
- Stable placement of the supplied official brand logo. Campaign/series labels, slide-title labels, duplicate text mastheads, footer counters and progress markers are not defaults; omit them unless the user explicitly approves them.
- Controlled use of accent colour; accent should signal emphasis, not decorate every slide.
- Visual variety comes from focal image, scale, crop, alignment and metaphor—not random changes to palette or type.
- Keep text readable at phone-feed size; simplify rather than shrink copy excessively.
- Ensure the CTA is a real, easy action and visually distinct from explanatory copy.
- No fabricated charts, statistics, testimonials, customer logos or documentary claims.

## 9. Evaluation and QA

Score each direction 1–5 for:
- editorial clarity;
- brand fit;
- visual distinctiveness;
- mobile legibility;
- narrative contribution;
- execution feasibility;
- continuity with the other slides.

Then inspect the complete sequence as a contact sheet. Check:
- one coherent campaign, not seven unrelated posters;
- a clear hook on slide one;
- each slide advances the argument;
- visual pacing varies without breaking the system;
- text is exact and legible;
- no invented marks or unverified tokens;
- safe margins, contrast, crop and export dimensions;
- final slide CTA invites the intended response.

The user is final creative authority. Do not mark a direction approved or publish without explicit approval.

## 10. Learning loop and documentation

After the user selects or rejects options, record what worked and why. Separate topic quality, copy quality, art direction, generator limitations and layout execution. Preserve selected directions, rejected directions and unresolved questions distinctly. Update the campaign record and verify the saved files by reading them back.

## 11. Research references and provenance

- **LICA Design Skills — Instagram Posts:** https://github.com/purvanshi/design-skills/blob/main/skills/design-instagram-posts.md  
  Useful principles: one idea per slide, repeated grid/title zone, strong opening hook, final CTA, mobile-first legibility and visual-consistency critique. Its skill is concise and does not specify a complete brand-specific carousel production system.
- **LICA Design Skills README:** https://github.com/purvanshi/design-skills  
  Documents the skill collection and its layout-annotation dataset context. The repository's comparative examples are useful process references, not proof that a particular design guarantees engagement.
- **EloPhanto Visual Storytelling:** https://github.com/elophanto/EloPhanto/blob/7bfc65d9af99857b8529a60a62b1fe242636d07c/skills/visual-storytelling/SKILL.md  
  Useful principles: beginning/conflict/resolution, emotional journey, progressive disclosure, photography direction and cultural sensitivity. Its generic success metrics are not adopted because the file does not provide verifiable evidence for them.
- **FluxOS Visual Design System Analysis:** https://github.com/Felproenca/FluxOS/blob/6233931daae835c8447e6793352f49a58f6836bc/visual-design-system-analysis.md  
  Useful as a broad pattern inventory for hierarchy, grid, spacing, photography and carousel pacing. Its specific engagement percentages, trend assertions, named-font prescriptions and colour recipes are not adopted as evidence or MSL Pro tokens.

These references inform craft only. The active brand profile and user's approved visual reference control brand-specific decisions.
