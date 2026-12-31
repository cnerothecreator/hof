# Creative Workflow — Shared Memory

**Status:** Updated 2027-01-01. Cross-project baseline; update after meaningful decisions and verified production stages.

## Authority
1. User's latest explicit instruction.
2. Latest approved project brief, brand profile, lyrics, references and visual canon.
3. Approved project-specific production bible and decisions.
4. This workflow and agent charter.
5. Public skills, generic defaults and agent suggestions.

## Durable creative principles
- Story and message before spectacle or decoration.
- Preserve the user's raw idea before refining it.
- One clear idea per static post; one advancing idea per carousel slide.
- Design with hierarchy, alignment, contrast, whitespace, consistent margins and mobile readability.
- Image generation and deterministic typography/layout are separate production stages.
- Use verified facts and distinguish metaphor, opinion and evidence.
- Brand identity is project-specific. Reuse the craft system, not another brand's palette, typography, voice or philosophy.
- Public GitHub skills are research inputs, not automatic authority. Check source, maintenance and licence; independently express adopted principles.
- Keep approved canon, proposal, open question, superseded decision and verified result distinct.
- Never claim a document was updated or an output approved without evidence.

## Cross-brand editorial production intake

- User represents multiple brands and wants one reusable HOF production workflow, with a separate saved identity for each brand.
- When the user requests content for an established brand, load its profile and ask only essential questions that are not already answered by saved context.
- When a new brand is introduced, conduct a concise conversational intake, progressively gather the relevant brand information, and save an isolated `brands/<BRAND-SLUG>/BRAND-PROFILE.md`.
- Shared HOF workflow stores reusable creative craft; each brand profile stores its own identity, audience, voice, positioning, content pillars, visual rules, constraints and approvals.
- MSL Pro is the first established brand. Its current source of truth remains `projects/MSL-PRO-EDITORIAL/PROJECT-BRIEF.md`; do not ask the user to repeat known information.
- Full operating procedure: `skills/CROSS-BRAND-PRODUCTION-INTAKE.md`.

## Existing cinematic principles
- The song interprets and emotionally colours an unfolding story; do not reduce it to literal lyric-by-lyric illustration.
- Build cause and effect, character objectives, knowledge gaps, dramatic irony, escalation and payoff.
- Camera movement must be motivated and have a defined endpoint.
- Direct observable performance: gaze, breath, hesitation, posture, hands, expression, timing and reaction.
- Physical comedy must have clear mechanics and consequences.
- Preserve exact approved lyrics, dialogue and Nigerian Pidgin cadence.
- Fifteen seconds is a generation unit, not an automatic scene boundary.
- General CNEROverse cinematic prompts max 2,200 characters including spaces; Common Sense music-video prompts remain under 2,000 characters unless explicitly changed.
- Connected generations inherit the actual preceding end state.
- Prompt compression must not degrade production quality.

## Shared agent model
THE CREATIVE coordinates specialists. OBSIDIAN maintains durable memory and verifies documentation. Only relevant specialists are assembled for a task. The user remains final creative authority.

## Existing source documents in Dropbox
- `/LEONARDO — PRODUCTION BIBLE/CNERO_LEONARDO_Production_Agents_and_Responsibilities_v2.md`
- `/LEONARDO — PRODUCTION BIBLE/CNEROVERSE CINEMATIC DIRECTOR — Cross-LLM Video Prompting Skill.paper`
- `/LEONARDO — PRODUCTION BIBLE/CNEROverse — Neurocreative Cinematic Production Director Skill.paper`
- `/LEONARDO — PRODUCTION BIBLE/LEONARDO — WAHALA UNLIMITED Comedy System & TREASURE Production Integration.paper`
- `/LEONARDO — PRODUCTION BIBLE/LEONARDO — Production Register_ Stories & CTAs.paper`

## Editorial design system
- Shared design craft lives in `skills/EDITORIAL-DESIGN-SYSTEM.md`.
- Brand-specific visual and editorial rules live in each brand's project brief/profile.
- The HOF repository's existing creative workflow was cinematic-focused; a dedicated editorial design skill and MSL Pro editorial project have now been added.
- LICA Design Skills is an initial research reference for Instagram/social layout. Key takeaways: mobile-first readability, one idea per carousel slide, a consistent grid, strong opening hook, final reader action and a visual-consistency critique.
- A prior conversation recorded a 31-image strategist reference review. Provisional observations: one dominant idea per post, controlled colour environment, typography-led messaging, deliberate composition/negative space, credible human subjects where relevant, editorial consistency with variation and concise memorable statements. Full image-by-image evidence is pending renewed access to the source set.
- Strategist analysis must extract the method, not imitate the surface: separately inspect audience tension/central idea/hook/message development/CTA/sequence logic and visual grammar/colour/type/composition/imagery/metaphor. Distinguish repeated patterns from exceptions and do not claim frequency without counting evidence.
- MSL Pro's earlier selected visual explorations include two-panel Nigerian creator portraits, golden sun/horizon humility metaphor, luxury African business-journal portrait and architectural perspective/humility; architectural perspective was the user's favourite. Do not attribute those treatments to the strategist without source evidence.
- Do not guess MSL Pro's exact font or HEX values. Verify website CSS, font assets, logo and Figma source first.
- MSL Pro editorial voice selected by user on 2026-12-30: philosophical storytelling that delivers practical business and personal-growth lessons.
- First MSL Pro experiment: one static post, not a carousel. Ten visual explorations are documented in `projects/MSL-PRO-EDITORIAL/PROJECT-BRIEF.md`.

## Editorial short-form motion (2027-01-01 — proposed shared extension)

- User requested updated reusable creative workflow in HOF. The new skill records a transferable method for premium editorial artist, lifestyle, event and short-form campaigns at `skills/EDITORIAL-SHORT-FORM-MOTION.md` and preserves source links in `research/EDITORIAL-SHORT-FORM-MOTION-RESEARCH.md`.
- Prioritise a recognisable human experience and an artist's original perspective, before cinematic effects. Everyday Nigerian creative labour, ordinary sounds and community may communicate artistry; avoid defaulting to clichés or comedy.
- Direct kinetic type as a physical editorial layer (mask/occlusion, tracking, perspective, parallax, settled readable holds) with exact copy. Verify final lettering on a phone; use controllable post-production for repair and brand marks.
- Use a supplied portrait as an explicit reference role, not a rule requiring identical pose or wardrobe. Do not store private portraits or confidential campaign facts in public workflow files.
- Sound-led match cuts connect real environmental textures to original sound design; do not import protected music or claim rights without evidence.
- Short-form requests may explicitly require under 2,100 characters. Count the actual prompt and respect any stricter project/model constraint; the general and Common Sense limits remain unchanged.
- Documentation change is not proof that any film, typography render or post has been generated, independently reviewed, approved or released.

## Update protocol
After each meaningful stage, record date, owner, decision, evidence/source, status and downstream impact. Keep shared memory cross-project; store detailed project-specific facts in the relevant project brief. Never silently replace approved decisions. Preserve prior versions and append a supersession note when a new user instruction changes earlier canon.


## HOF-AE-001 — shared agent execution standard (adopted 2026-12-30)

- HOF now has a repository-wide operating standard at root AGENTS.md and a detailed skill at creative-workflow/skills/AI-EXECUTION-AND-EVIDENCE-STANDARD.md.
- It applies across creative, editorial, research, design, engineering and documentation agents, alongside each domain's own instructions.
- Mandatory cycle: Orient → Select → Classify authority → Plan → Execute → Verify → Correct → Record → Handoff.
- Performance objective: exceed the verified useful output of the approximately 20-minute-16-second MSL Pro benchmark without trading away accuracy, creative quality, safety, independent review or OWNER authority.
- A prompt is not proof of generated media; a draft is not publication; implementation is not verification; and an agent's self-assessment is not independent review.
- Agents must use precise status vocabulary, preserve specialist ownership and record exact source/version, evidence, limitations and next owner.
