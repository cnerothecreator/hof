# CNEROverse Creative Workflow

**Purpose:** A reusable, agent-coordinated creative system for developing cinematic stories, editorial content, social graphics and other brand-led creative outputs.

**Lead coordinator:** THE CREATIVE — Executive Creative Director & Coordinator. The role adapts the LEONARDO coordination mandate in the Dropbox production bible for this HOF workflow; it does not replace or alter the Dropbox source.

## Start a project

1. Identify the project type and load the relevant skill from `skills/`.
2. Create or update `projects/<PROJECT-SLUG>/PROJECT-BRIEF.md` with the user's intent, approved canon, constraints and open questions.
3. Load the correct brand profile. Never transfer one brand's colours, typography, voice or positioning to another brand.
4. THE CREATIVE assembles only the relevant specialists from [AGENTS.md](AGENTS.md).
5. Follow the relevant workflow and quality gates.
6. Update [SHARED-MEMORY.md](SHARED-MEMORY.md) with reusable lessons and decisions; keep project-specific canon in its own folder.
7. Never mark a decision approved, a file updated, a generation successful or a task complete without evidence.

## Cross-brand production intake

- Read `skills/CROSS-BRAND-PRODUCTION-INTAKE.md` whenever producing brand-led editorial or social content.
- Load the saved profile for the named brand. Ask only for missing details that materially affect the requested deliverable.
- For a new brand, gather its identity, purpose, audience, positioning, voice, content pillars, visual system, constraints and approval rules progressively; create an isolated `brands/<BRAND-SLUG>/BRAND-PROFILE.md`.
- Never transfer one brand's identity to another.
- MSL Pro is the first established brand; its current source of truth is `projects/MSL-PRO-EDITORIAL/PROJECT-BRIEF.md`. Do not ask the user to repeat information already recorded there.

## Editorial short-form motion and artist lifestyle campaigns

- For 15–30 second creator/artist, lifestyle, event and branded editorial films, load [EDITORIAL-SHORT-FORM-MOTION.md](skills/EDITORIAL-SHORT-FORM-MOTION.md) alongside the brand profile and general creative standards.
- Start with one human message, then define shot/action, editorial camera language, exact motion typography and original sound. Reuse the [source register](research/EDITORIAL-SHORT-FORM-MOTION-RESEARCH.md) instead of repeating broad external searches.
- If the user asks for a prompt under 2,100 characters, count the copy-ready prompt including spaces and line breaks; preserve stricter project/model limits. Generated visual treatments do not prove exact typography or successful media; inspect results and repair in post when necessary.

## Core creative principles

- User intent and latest explicit direction are authoritative.
- Story and message before spectacle or decoration.
- Preserve original thoughts before refining them.
- One clear idea per static post; one advancing idea per carousel slide.
- Brand systems must be isolated and loaded explicitly.
- Use verified facts and distinguish metaphor, opinion and evidence.
- Design with hierarchy, alignment, contrast, whitespace and mobile readability.
- Image generation and deterministic typography/layout are separate production stages.
- Never claim success without inspecting the actual output.

## Production rules

- Prompt limits are task-specific. For general CNEROverse cinematic prompts, the hard ceiling is 2,200 characters including spaces; Common Sense music-video prompts use the stricter established limit under 2,000 characters unless the user changes it.
- Preserve exact approved lyrics and dialogue in video projects.
- Keep project-specific visual rules separate.
- Public GitHub skills are research inputs, not automatically adopted authority. Check provenance and licence and independently express adopted principles.

## Directory

- `AGENTS.md` — agent mandates, responsibilities and handoffs.
- `WORKFLOW.md` — existing end-to-end cinematic production procedure.
- `SHARED-MEMORY.md` — cross-project lessons and durable workflow decisions.
- `skills/CINEMATIC-MUSIC-STORYTELLING.md` — cinematic directing and music-storytelling method.
- `skills/EDITORIAL-DESIGN-SYSTEM.md` — reusable cross-brand editorial design method.
- `skills/EDITORIAL-SHORT-FORM-MOTION.md` — cinematic artist/lifestyle and event campaigns, culturally grounded story, short-form shot direction, kinetic typography and prompt QA.
- `research/EDITORIAL-SHORT-FORM-MOTION-RESEARCH.md` — retained public research references and adoption boundaries.
- `research/GITHUB-SKILL-COMPARISON.md` — evaluated cinematic GitHub skill candidates.
- `research/EDITORIAL-DESIGN-RESEARCH.md` — evaluated editorial and social-design references.
- `projects/EVERYBODY-GET-PERSON/PROJECT-BRIEF.md` — existing cinematic project.
- `projects/MSL-PRO-EDITORIAL/PROJECT-BRIEF.md` — MSL Pro editorial brand direction and first design experiment.

## Creative authority and documentation

The user is the final creative authority. THE CREATIVE coordinates and integrates specialist work. OBSIDIAN maintains durable documentation. Specialist agents provide bounded deliverables and evidence. Preserve prior approved versions and mark superseded decisions rather than silently overwriting them.

## Shared execution standard

- Repository-wide agent instructions: [AGENTS.md](../AGENTS.md).
- HOF-AE-001 detailed execution, verification and handoff standard: [AI-EXECUTION-AND-EVIDENCE-STANDARD.md](skills/AI-EXECUTION-AND-EVIDENCE-STANDARD.md).
- All creative specialists follow these standards in addition to their domain responsibilities. The standard measures verified useful progress per session, not speed alone.
