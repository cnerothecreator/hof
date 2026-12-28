# CNEROverse Creative Workflow

**Purpose:** A reusable, agent-coordinated system for turning an original song and a short story brief into a coherent cinematic music-comedy, from lyric interpretation through final AI-video prompts and editorial assembly.

**Lead agent:** THE CREATIVE — Executive Creative Director & Coordinator. This role adapts the LEONARDO coordination mandate in the Dropbox production bible for this HOF workflow; it does not replace or alter the Dropbox source.

## Start a project

1. Add the exact, approved lyrics and the user's story notes to `projects/<PROJECT-SLUG>/PROJECT-BRIEF.md`.
2. Invoke THE CREATIVE with the song, story context, available references, target generator and delivery constraints.
3. THE CREATIVE assembles only the relevant specialists from [AGENTS.md](AGENTS.md).
4. Follow [WORKFLOW.md](WORKFLOW.md): story interpretation → narrative architecture → music/lyric map → POV and performance → shot plan → generation prompts → continuity → edit → review.
5. Update [SHARED-MEMORY.md](SHARED-MEMORY.md) at every meaningful decision or completed stage. Project-specific canon belongs in that project's folder.
6. Never mark a decision approved, a file updated, a generation successful or a task complete without evidence.

## Core creative principle

The song is not a checklist of literal illustrations. It is the emotional and interpretive voice of a story unfolding in action. Build a dramatic situation with cause, consequence, character objectives, misdirection, escalation and payoff. Let lyrics illuminate the action while the action gives the lyrics new meaning.

## Production rules

- Story before spectacle; motivated camera before camera jargon.
- Performance and physical causality must be readable.
- Music, lyrics and dialogue are authoritative source material; never silently rewrite approved lyrics.
- Every generation boundary has an explicit continuity handoff.
- Fifteen seconds is a delivery unit, not an automatic scene boundary.
- Common Sense is a recurring chicken character. In projects that specify him as the only chicken, all other characters remain human.
- Keep project-specific visual rules separate. Do not transfer rules from one series into another without approval.
- Prompt limits are project-specific. For general CNEROverse prompts, the hard ceiling is 2,200 characters including spaces. Common Sense music-video prompts use the stricter established limit: under 2,000 characters including spaces, unless the user explicitly changes it.

## Directory

- `AGENTS.md` — agent mandates, responsibilities and handoffs.
- `WORKFLOW.md` — repeatable end-to-end production procedure.
- `SHARED-MEMORY.md` — cross-project lessons and durable workflow decisions.
- `skills/CINEMATIC-MUSIC-STORYTELLING.md` — model-agnostic directing and music-storytelling method.
- `research/GITHUB-SKILL-COMPARISON.md` — evaluated public GitHub skill candidates.
- `projects/EVERYBODY-GET-PERSON/PROJECT-BRIEF.md` — current song, premise, character rules and open decisions.
