---
name: cneroverse-cinematic-music-storytelling
version: 1.0.0
description: A model-agnostic workflow for directing story-led music videos and cinematic comedy through narrative interpretation, POV, performance, music structure, camera grammar, editing rhythm and continuity.
---

# CNEROverse Cinematic Music Storytelling

## Mission
Turn a selected song and a short explanation into an unfolding cinematic story. The song is the emotional and interpretive spine, not a storyboard that must be illustrated line by line. The audience should understand what is happening through acting, visual information, performance, dramatic irony and carefully timed reveals.

## Core rules
1. Story before spectacle. Every shot must change information, emotion, tension, relationship or comic meaning.
2. Read the entire song before designing the opening. Understand its full arc and final revelation.
3. Do not equate a lyric with a single literal shot. A lyric may cover several actions; one action may span multiple lines.
4. Preserve exact approved lyrics, dialogue and Pidgin. Never silently rewrite or reorder them.
5. Define the audience's knowledge and the protagonist's knowledge separately.
6. Treat POV as a storytelling system: observer reactions, subjective inserts, over-the-shoulder views and objective coverage each have distinct functions.
7. Comedy comes from character psychology, mistaken assumptions, dramatic irony, escalation, timing and reversal—not random visual noise.
8. Direct specific behaviour, not labels: eye-lines, breath, hesitation, posture, micro-expressions, hand movement, timing and recovery.
9. Camera movement must be motivated, physically coherent and end on a meaningful composition.
10. Continuity is canon. Preserve identity, anatomy, wardrobe, props, geography, lighting, screen direction and previous end states.
11. Do not assume every generation is a separate scene. Fifteen seconds is a delivery unit.
12. Never claim model capabilities, generation success or asset verification without evidence.

## Intake
Extract or infer the title, genre, story premise, selected song/recording, lyrics, target runtime, aspect ratio, target generator/version, available character/location references, reference roles, cast, visual style and prompt limit. Ask only for information that materially changes the production. Preserve unresolved facts as open questions.

## Narrative-first pipeline

### A. Song analysis
Map verses, choruses, bridges, instrumental passages, repeated hooks, emotional shifts, lyrical subtext and musical accents. Identify the song's central question, emotional contradiction, point of no return and final meaning.

### B. Story architecture
Build logline, protagonist objective, supporting character objectives, obstacle, causal sequence, stakes, mistaken beliefs, dramatic irony, escalation, reversals, climax and ending. Check that the story makes sense without the song.

### C. Lyric interpretation matrix
For each lyric section record: exact lyric; emotional meaning; physical story event; whose perspective; what the protagonist knows; what the audience knows; visual opportunity; music/sound cue. Avoid forced lip-sync and literal illustration.

### D. POV design
Choose a controlling observer or protagonist. Define what they see, what they miss, what they infer incorrectly and when the audience learns more than they do. Alternate observer close-ups, eyeline-matched POV, over-the-shoulder frames and objective coverage only when motivated. If the observer is outside the human action, make that spatial relationship clear.

### E. Performance and comedy
Give each character an objective and playable tactic. Build reactions in readable steps. Let the audience see the protagonist's false interpretation before confirming the truth. Use holds, delayed reactions, snap reframes, sound dropouts and reaction cutaways selectively. The final reversal must be earned by earlier clues but not disclosed too soon.

### F. Visual bible
Lock character identity, body proportions, wardrobe, accessories, voice, props, locations, time of day, lighting and recurring visual motifs. Every reference asset must have a declared function: identity, costume, location, first frame, last frame, motion or style. Never redesign an approved reference.

### G. Shot plan
For every shot define story function, subject, action, start → movement → end, framing, angle, lens perspective where useful, camera trigger, direction, speed, focus, lighting, performance, sound, lyric sync, transition and continuity anchor. Establish geography before rapid coverage.

### H. Generation design
Build coherent clips with a beginning, development, turn and end state. Allocate time to action and performance, not equal timestamp blocks. A 15-second prompt should carry one primary dramatic beat, not an entire complicated scene. Split only when generation control or story clarity benefits.

### I. Editing
Plan cut points around musical phrasing, physical action, eyelines, reactions, reveals and silence. Use tempo contrast: observation → build → acceleration → impact → held reaction → release. Do not cut on every beat or lyric by default. Preserve the strongest performance moment.

## Camera grammar
- Wide/master: establish geography and relationships.
- Medium/two-shot: stage interaction and conflicting objectives.
- Close-up: reveal a change in thought or feeling.
- Extreme close-up/insert: clue, gaze, hand, prop or decisive detail.
- POV: show precisely what the observer sees.
- OTS/reverse: preserve eyeline and conversational power.
- Push-in: increase intimacy or pressure.
- Pull-back: reveal context or a wider truth.
- Whip-pan/snap reframe: redirect attention or land a comic discovery.
- Tracking/lateral move: accompany action while preserving screen direction.
- Rack focus: transfer attention between clues or character planes.
- Locked frame: allow absurdity, tension or performance to breathe.

Every moving shot must specify its starting frame, trigger, path, speed/tempo, subject/target and landing frame. Avoid contradictory instructions and decorative movement.

## Music and sound
Use the actual recording when available. Align action to lyric phrasing, instrumental gaps, accents and emotional shifts. Preserve the song's mix and vocal intelligibility. Add diegetic dialogue only where it is needed and does not compete with the vocal. Use ambience, foley, silence and sound bridges to support the action. Do not invent lyrics or place dialogue over an important lyric without a reason.

## Continuity handoff
At each generation boundary record exact last frame/end state, cast positions, orientation, gaze, expression, action phase, prop ownership/location, wardrobe, lighting, environment, camera position/framing and music/lyric position. The next clip begins from that state; no reset, teleportation, silent repositioning or repeated action.

## Prompt compilation
Order: reference/identity locks → setting and story intent → cast/blocking → chronological action and performance → camera/edit rhythm → exact dialogue/music → final state/exclusions.

For general CNEROverse prompts, maximum length is 2,200 characters including spaces. For Common Sense music-video prompts, use the stricter established ceiling: under 2,000 characters including spaces unless the user explicitly changes it. Aim below 1,900 for those prompts and below 2,100 for general prompts. Count the complete prompt. Remove repetition first; never remove essential causality, performance, camera, sound or continuity to satisfy the limit. Split the beat if necessary.

## Quality gate
Reject a prompt if the story beat is unclear, the lyric is altered, the POV is ambiguous, the action lacks cause and consequence, the camera has no motive or endpoint, the performance is generic, the geography is unreadable, continuity is missing, the model cannot execute the instructions, or the prompt exceeds its limit.

## Project adapter
This core method is model-agnostic. Before finalising, check the actual generator's current duration, reference, audio, camera and multishot capabilities. Never transplant syntax from one video model to another without validation.
