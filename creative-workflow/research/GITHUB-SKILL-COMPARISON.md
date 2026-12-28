# GitHub Skill Review — Cinematic Storytelling, Music Video Direction and AI Video Production

**Review date:** 2026-12-28  
**Purpose:** Identify reusable public skills that can strengthen a CNEROverse agent workflow for story-led music comedy.  
**Method:** Compare public GitHub skill documents and workflow references for narrative architecture, cinematic direction, camera grammar, performance, music/sound, editing, continuity, model adaptation and production QA. This is a qualitative fit assessment, not a claim of benchmark-tested performance.

## Ranked shortlist

| Rank | Repository / skill | Strongest contribution | Limitation for this project | Fit |
|---:|---|---|---|---|
| 1 | [MatsuriMW/aigc-skills-and-agents — cinematic-director](https://github.com/MatsuriMW/aigc-skills-and-agents/tree/main/skills/cinematic-director) | Broad director/previs workflow: story/subtext, beat sheets, blocking, shot coverage, keyframes, motion prompts, sound, editing, continuity and QC repair. Modular routing avoids loading irrelevant references. | Large and modular; mixed MIT / CC-BY-NC-SA licensing means do not copy its wording or assets into a commercial workflow without resolving the applicable terms. | Excellent |
| 2 | [AKCodez/higgsfield-claude-skills — seedance-cinematic](https://github.com/AKCodez/higgsfield-claude-skills/tree/master/01-cinematic) | Detailed cinematic camera vocabulary, hooks, movement descriptions and Seedance/Higgsfield-specific input guidance. | Tool-specific; overemphasises a universal two-second hook and includes broad retention claims that should not be treated as verified directing laws. Less complete as a story architecture. | High, as a camera/model adapter |
| 3 | [jackvidal/seedance-director](https://github.com/jackvidal/seedance-director) | Strong multishot prompting, explicit reference-role assignment, story arcs, exact prompt limits and practical audio/video/image reference handling. | Specifically designed for Seedance 2.0; its output-only rule and 2,480-character limit conflict with this workflow's broader planning and 2,200-character standard. | High, as a model adapter |
| 4 | [kaigani/codeywood — video-director](https://github.com/kaigani/codeywood/tree/main/skills/production/video-director) | Practical AI-video pipeline tiers, continuity strategies, reference-to-video planning and explicit soundscape requirements. | Bound to a particular tool stack and server workflow; many technical details should not be assumed portable. | High, for production engineering |
| 5 | [Openpod/impractical-video — storyboard-image-direction](https://github.com/Openpod/impractical-video/tree/main/skills/storyboard-image-direction) | Excellent visual storytelling principle: one clear idea per frame, control the eye path, use gesture/objects/light to communicate meaning and create a question that pulls the next frame. | Focused on storyboard stills and keyframes, not complete song structure, music sync or final editing. | High, for visual beat design |
| 6 | [agentara/skills — video-plan](https://github.com/agentara/skills/tree/main/skills/aigc/video-plan) | Short-form story arcs, timed scenes, scene summaries and practical conversion of a brief into a production plan. | More generic social-video planning; duration defaults and scene rules can become rigid, and it does not deeply direct acting or continuity. | Good |
| 7 | [Adityaraj0421/ai-cinematic-video-director-claude-skill — ai-storyboard-to-video](https://github.com/Adityaraj0421/ai-cinematic-video-director-claude-skill) | Clear script/storyboard → scene breakdown → shot list → prompt package → editing timeline pipeline. | Basic shot grammar and largely linear; limited sophistication around musical storytelling, character knowledge, comedy and dramatic irony. | Good foundation |
| 8 | [astDeniss/business-skills — video-production](https://github.com/astDeniss/business-skills/tree/main/video-production) | Traditional production discipline: briefs, storyboards, shot lists, logistics, run sheets, edit briefs and review rounds. | Designed mainly for live/brand shoots and production administration, not AI-generated cinematic narrative. | Useful for operations |
| 9 | [sokphaladam/cr-content — AI-DIRECTOR](https://github.com/sokphaladam/cr-content/blob/main/docs/AI-DIRECTOR.md) | End-to-end product vision for script-to-video automation, including storyboard, assets, voice, timeline, rendering and quality inspection. | An application implementation brief rather than a reusable directing skill; product architecture is not the same as creative direction. | Adjacent reference |
| 10 | [Bomx/OpenVideo — workflow examples](https://github.com/Bomx/OpenVideo/blob/main/WORKFLOW_EXAMPLES.md) | Practical production automation, render/assembly workflows, FFmpeg and delivery packaging. | Stronger on video assembly automation than story interpretation, camera direction or acting. | Adjacent technical reference |

## Internal CNEROverse source assets

The public shortlist should be treated as research, not as the authority for this user's workflow. The most relevant existing internal foundation is already in Dropbox:

1. **CNEROVERSE CINEMATIC DIRECTOR — Cross-LLM Video Prompting Skill** (2026-12-23): model-agnostic directing, motivated camera, pacing, physical comedy, continuity, exact dialogue and a 2,200-character hard limit.
2. **CNEROverse — Neurocreative Cinematic Production Director Skill** (2026-12-25): Nigerian production specificity, reference identity lock, Common Sense character consistency, physical realism, safety review and 15-second directing.
3. **CNERO_LEONARDO_Production_Agents_and_Responsibilities_v2.md** (2026-12-12): specialist department mandates, executive coordination, authority order and handoffs.
4. **LEONARDO — WAHALA UNLIMITED Comedy System & TREASURE Production Integration** (2026-12-12): comedy mechanics, escalation, reaction timing, camera language and separation of project-specific rules.

## Recommendation

Use the existing CNEROverse cross-LLM and neurocreative skills as the foundation. Add the best external methods selectively:
- Matsuri: modular full-production routing and diagnostic/QC discipline.
- Openpod: one visual idea per frame and eye-path design.
- Jack Vidal: explicit reference roles and multishot model adaptation.
- Kaigani: production-tier thinking and explicit soundscape/continuity controls.
- Agentara and Adityaraj: practical scene/shot/prompt/assembly pipeline.
- astDeniss and Bomx: operations and delivery checks where needed.

Do not clone public skill text. Build an original CNEROverse method from the user's existing internal canon and independently expressed directing principles. Verify each repository's current license before redistributing any source material.
