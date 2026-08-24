---
name: shorts-brief
description: >
  This skill should be used when the user has a rough idea for a short-form video and
  wants it turned into a validated concept — "I have an idea for a video", "is this a
  good short idea", "develop this concept", "/shorts-brief". It stress-tests the idea
  against three viral criteria, scores it, and writes a complete brief into project.json
  for the rest of the pipeline. Use it as stage 1 of make-short or standalone to sanity
  check an idea before spending anything.
metadata:
  version: "0.1.0"
---

# shorts-brief — rough idea to validated concept

Turn a one-line idea into a brief specific enough to script from. This stage costs
nothing and prevents the expensive mistake: generating 25 images for a concept that was
never going to retain.

## Run

1. Ensure a project exists: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py init <dir> --slug <slug>`
2. Read `${CLAUDE_PLUGIN_ROOT}/references/criteria.md` for the scoring rubric and worked examples.
3. Read `${CLAUDE_PLUGIN_ROOT}/references/phases.md` for the six-phase structure the brief must map to.

## Step 1 — Interrogate the idea

Take whatever the user gave you, however vague, and derive:

- **SUBJECT** — the single thing being transformed. One subject. Never two.
- **BEFORE STATE** — visceral and concrete. Not "dirty" but "grey with matted dirt at the roots".
- **AFTER STATE** — aspirational and concrete.
- **THE ABSURD CONSTRAINT** — what makes the process irrational. This is the engine of the video.
- **THE NUMBER** — a quantity or precision claim. Every video needs one. "4,000 tangles", "exactly 4mm", "all 99 of them".
- **PREDICTED TOP COMMENT** — write the comment you expect. If you can't, there is no hook.

Do not ask the user for these. Derive them, then show your work and let them correct you.
A user who says "something with cars" should get back a fully specified concept, not
five questions.

## Step 2 — Score against the three criteria

Score 1–5 on each. **Anything below 4 on any criterion fails.**

| Criterion | The test |
|---|---|
| **Universal relatability** | Would a 10-year-old and an 80-year-old both understand the first shot with no explanation? |
| **Emotional hook** | Can you name the emotion (absurdity, satisfaction, disgust-to-relief, awe, tension) and predict the top comment? |
| **Completion compulsion** | Is a specific, checkable goal declared in the first 3 seconds that the viewer must stay to see fulfilled? |

Be harsh. Most ideas should fail. When one fails, do not soften it — say which criterion
failed and offer two repaired versions that keep what the user liked.

## Step 3 — Map to the six phases

Fill every one of these. A blank means the video is not ready to script.

- **DECLARE** — the opening line, verbatim, containing the number
- **ASSESS** — what is measured, with what named tool
- **ISOLATE** — the single unit attacked, and how many there are
- **PROCESS** — the bulk treatment and its stated duration
- **BUILD** — what is refined, to what precision
- **REVEAL** — how before and after are presented side by side
- **LOOP DEVICE** — how the last shot visually rhymes with the first

## Step 4 — Variation check

If `project.json` files exist for earlier videos in the parent folder, read their briefs.
This video must differ from the most recent one on **at least two** of: subject, problem
type, tool, environment, reveal device, emotional register, structure. Name which two.

This is not bureaucracy — it is the thing that keeps the channel monetizable under
YouTube's inauthentic-content policy. If the user pushes back, explain that and let them decide.

## Step 5 — Write the brief

Write the `brief` object into `project.json` (see `${CLAUDE_PLUGIN_ROOT}/references/pipeline.md` for the exact
shape), then mark the stage:
`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py set <dir> --stage brief`

## Output to the user

The filled worksheet, the three scores with one line of justification each, the two
variation axes, and — if anything scored below 4 — the honest verdict and the repair.
Keep it to a compact block, not an essay.
