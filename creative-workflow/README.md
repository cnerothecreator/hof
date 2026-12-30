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
- MSL Pro is an established brand; its current source of truth is `projects/MSL-PRO-EDITORIAL/PROJECT-BRIEF.md`.
- MREN Africa has an isolated profile at `brands/mren-africa/BRAND-PROFILE.md` and customer-first marketing brief at `projects/MREN-AFRICA-MARKETING/PROJECT-BRIEF.md`.
- Use `skills/CUSTOMER-FIRST-MARKETING-COMMUNICATION.md` for customer-first brand messaging and marketing work. Do not change MREN's codebase, product architecture, features or technical roadmap through this workflow.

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
- `research/GITHUB-SKILL-COMPARISON.md` — evaluated cinematic GitHub skill candidates.
- `research/MARKETING-SKILL-BENCHMARK.md` — evaluated public marketing skill candidates, trade-offs and HOF recommendations.
- `skills/CUSTOMER-FIRST-MARKETING-COMMUNICATION.md` — customer-first marketing and communication method.
- `brands/mren-africa/BRAND-PROFILE.md` — MREN Africa's isolated brand identity and approved customer-first positioning.
- `projects/MREN-AFRICA-MARKETING/PROJECT-BRIEF.md` — MREN's marketing communication project brief.
- `research/EDITORIAL-DESIGN-RESEARCH.md` — evaluated editorial and social-design references.
- `projects/EVERYBODY-GET-PERSON/PROJECT-BRIEF.md` — existing cinematic project.
- `projects/MSL-PRO-EDITORIAL/PROJECT-BRIEF.md` — MSL Pro editorial brand direction and first design experiment.

## Creative authority and documentation

The user is the final creative authority. THE CREATIVE coordinates and integrates specialist work. OBSIDIAN maintains durable documentation. Specialist agents provide bounded deliverables and evidence. Preserve prior approved versions and mark superseded decisions rather than silently overwriting them.

## Shared execution standard

- Repository-wide agent instructions: [AGENTS.md](../AGENTS.md).
- HOF-AE-001 detailed execution, verification and handoff standard: [AI-EXECUTION-AND-EVIDENCE-STANDARD.md](skills/AI-EXECUTION-AND-EVIDENCE-STANDARD.md).
- All creative specialists follow these standards in addition to their domain responsibilities. The standard measures verified useful progress per session, not speed alone.
