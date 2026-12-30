# End-to-End Cinematic Music Storytelling Workflow

## Phase 0 — Intake and source lock
**Owner:** THE CREATIVE; support: OBSIDIAN.

Capture the exact song/lyrics, recording if available, user's story notes, intended platform, aspect ratio, target generator, clip duration, references and hard prompt limit. Preserve the supplied lyric text exactly. Identify what is approved and what remains uncertain. Never infer a missing ending or character relationship as fact.

## Phase 1 — Understand the song as a whole
**Owner:** SONIC + STORYMASTER.

Listen/read from beginning to end before designing shots. Map:
- verses, pre-choruses, choruses, bridges, instrumental breaks and repeated hooks;
- literal meaning, emotional subtext, irony and shifts in the singer's understanding;
- changes in energy, tempo, vocal delivery and musical emphasis;
- what the audience knows at each point versus what the protagonist knows.

**Gate:** The team can explain the song's full emotional and narrative journey in a paragraph without describing camera shots.

## Phase 2 — Build the independent dramatic story
**Owner:** STORYMASTER.

Write a logline and causal story outline. Define each character's want, belief, knowledge, secret (if established), obstacle and relationship to the protagonist. Identify setup, escalation, reversals, dramatic irony, climax and payoff. The story must work as a coherent sequence of events; it must not become a slideshow of lyric illustrations.

## Phase 3 — Lyric-to-story interpretation
**Owner:** STORYMASTER + SONIC.

Create a table with columns: lyric phrase/section; what it means emotionally; what is physically happening; whose perspective; audience knowledge; visual opportunity; sound/sync note. One lyric can cover several actions; one action can unfold across several lyric lines. Use instrumental passages for visual storytelling and reactions. Do not force literal lip-sync unless requested.

## Phase 4 — Point of view and audience information
**Owner:** STORYMASTER + FRAME.

Choose the controlling POV for each sequence: protagonist, observer, objective audience view, subjective POV or alternating perspectives. If an observer character frames the story, specify:
- what the observer can physically see;
- what they understand or misunderstand;
- when their gaze directs the audience;
- when to show the observer's reaction versus their literal POV;
- what information is withheld or revealed.

Do not confuse “the observer is watching” with showing only a first-person camera. Use motivated alternation between observer reaction shots, over-the-shoulder frames and true POV inserts.

## Phase 5 — Comedy and emotional design
**Owner:** STORYMASTER + METHOD + CUTTER.

For comedy, identify the engine: mistaken belief, dramatic irony, social contradiction, escalation, status reversal, callback or physical consequence. Build the joke from character psychology, not random accidents. Let the actors play the circumstances truthfully; comedy comes from the audience recognising the gap between what characters believe and what is actually happening. Use reaction timing and silence deliberately.

For drama, identify stakes and emotional change. Do not sacrifice emotional truth for a punchline.

## Phase 6 — Production design and character lock
**Owner:** LUMEN + VISION + ANCHOR.

Create a visual bible for recurring characters and locations. Record identity, body proportions, costume, accessories, voice, props, environment, lighting and screen direction. Each reference asset must have a declared purpose. If a project says one specific animal character only, enforce that distinction in every scene and negative constraint.

## Phase 7 — Shot and camera plan
**Owner:** FRAME + METHOD + STORYMASTER.

For each shot define:
1. story purpose;
2. subject and action;
3. start position → movement → end position;
4. shot size, angle and composition;
5. camera movement, trigger, direction, pace and landing;
6. performance and reaction;
7. lighting and depth;
8. lyric/audio sync;
9. transition and continuity anchor.

Use a wide/master when geography must be understood, close-ups when emotion or information changes, inserts for clues, POV when the audience must see exactly what an observer sees. Do not cut for variety alone.

## Phase 8 — Segment into generation units
**Owner:** CUTTER + CONTROL + ANCHOR.

Divide the story into coherent generation units. Fifteen seconds is a useful delivery unit, not an automatic scene boundary. Each unit needs a clear beginning, development, turn and end state. Allocate time to action complexity, lyric phrasing and reaction holds. If the model cannot reliably execute the whole beat, split it into connected generations and pass exact end-state information forward.

## Phase 9 — Prompt compilation
**Owner:** THE CREATIVE + FRAME + METHOD + SONIC.

Use the target model's actual input capabilities. Compile concise executable instructions in this order:
- references and continuity locks;
- setting and dramatic intent;
- cast and blocking;
- chronological action/performance beats;
- camera and editing rhythm;
- exact dialogue/lyrics and sound;
- ending state and exclusions.

For general CNEROverse prompts, the hard ceiling is 2,200 characters including spaces. For Common Sense music-video prompts, apply the stricter project rule: under 2,000 characters including spaces unless the user explicitly changes it. Count the final copy-ready prompt; do not estimate. Compress repetition before removing story-critical action, acting, camera, music or continuity. Split the beat if essential information cannot fit.

## Phase 10 — Independent quality gates
**Owner:** CONTROL; review by ANCHOR and THE CREATIVE.

Check:
- narrative clarity and cause/effect;
- lyric accuracy and sync;
- character objectives and readable acting;
- motivated camera movement and coherent geography;
- realistic physical mechanics;
- continuity across references and clip boundaries;
- model-specific feasibility;
- prompt length;
- safety and cultural specificity;
- a strong, legible ending frame.

Reject prompts that are merely adjective-heavy, overstuffed, contradictory or visually impressive but narratively empty.

## Phase 11 — Generation review and repair
**Owner:** CONTROL + relevant specialist.

Inspect generated footage against the approved prompt. Report observable successes, deviations, defects and repair instructions. Do not mark a generation complete based on prompt quality alone. If a character drifts, assign ANCHOR/VISION; if action is unclear, assign METHOD/FRAME; if story is unclear, assign STORYMASTER; if pacing is weak, assign CUTTER/SONIC.

## Phase 12 — Assembly and learning
**Owner:** CUTTER + OBSIDIAN + THE CREATIVE.

Assemble in story and music order. Check joins, sync, continuity, reaction timing and final payoff. Record what worked, what failed, why, and the next experiment. Update shared memory only with reusable lessons; store project-specific facts in the project bible. Keep original lyrics and prior approved versions recoverable.


## Cross-domain execution standard — HOF-AE-001

Before Phase 0 and throughout every phase, all agents follow the repository-wide AGENTS.md and skills/AI-EXECUTION-AND-EVIDENCE-STANDARD.md. The creative phases below define the domain method; HOF-AE-001 defines the execution discipline.

Every phase must have a named owner, bounded deliverable, approved source/canon, acceptance checks and explicit stop conditions. A prompt is not a generated result. A generated result is not approved until inspected. A draft is not published. A proposed story or design direction is not canon until the user approves it. Record failures and repairs, preserve prior approved versions, and hand off exact next actions.
