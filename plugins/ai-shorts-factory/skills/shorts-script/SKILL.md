---
name: shorts-script
description: >
  This skill should be used when the user needs the narration script for a short-form
  video — "write the script", "script this video", "draft the voiceover", "/shorts-script".
  It converts a validated brief into a timecoded, phase-tagged script of 115-125 words
  built to a 52-second reference structure, then presents it as the pipeline's first
  approval gate. Use as stage 2 of make-short or standalone against an existing brief.
metadata:
  version: "0.1.0"
---

# shorts-script — brief to timecoded script

Produce roughly 120 words that will carry 25 shots across 52 seconds, then stop for
human approval. This is the last free stage.

## Run

1. `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py check <dir> --stage script`
   — if it reports a missing brief, run `shorts-brief` first.
2. Read `${CLAUDE_PLUGIN_ROOT}/references/phases.md` for the per-phase sentence formulas and the reference build.

## The budget

| Phase | Window | Scenes | Words |
|---|---|---|---|
| DECLARE | 0:00–0:05.4 | 2 | 12–14 |
| ASSESS | 0:05.4–0:14 | 4 | 19–23 |
| ISOLATE | 0:14–0:26 | 6 | 27–31 |
| PROCESS | 0:26–0:36 | 5 | 22–26 |
| BUILD | 0:36–0:44 | 5 | 17–21 |
| REVEAL | 0:44–0:52 | 3 | 8–12 (or silent) |

**The total is the constraint: 115–125 words.** The per-phase ranges above are guides for
distribution — hitting every one of them individually can still land you outside the total,
so the total wins. Count the words. State the count. A script that overruns is the most
common reason a video misses the Shorts slot.

## Hard rules

1. The first word carries information. No greeting, no "today on", no "so".
2. Present tense, active voice, first person plural.
3. Every phase contains at least one hard number.
4. Deadpan. **Never** acknowledge that the process is absurd — that is what makes it land.
5. No filler adjectives: amazing, incredible, beautiful, perfect.
6. One idea per sentence. Each sentence must be illustratable by one shot.
7. Vary sentence length deliberately. End phases on the short one.
8. Use "one by one" or an equivalent in ISOLATE.
9. The final line calls back to the opening declaration.
10. REVEAL may be silent. Silence after 44 seconds of narration is strong punctuation —
    consider it rather than defaulting to words.

## Self-editing pass — mandatory

Draft, then audit your own draft against this list and fix what it catches. Do not show
the user the first draft.

| Failure | Fix |
|---|---|
| Opens with throat-clearing | Delete the first sentence |
| Explains the joke | Cut every self-aware aside |
| Vague quantity ("several", "many") | Replace with a hard number |
| Uniform sentence length | Break the rhythm |
| Over budget | Cut 25% and re-time |
| Weak final line | Rewrite it — this line is the loop |

## Write it

Write `script` into `project.json` as `{target_seconds, word_count, lines: [...]}` where
each line is `{in, out, phase, text}`. Timings must be contiguous and must sum to the
target. Then:
`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py set <dir> --stage script`

## GATE 1 — stop here

Show the user:
- the full timecoded script, phase-tagged
- word count and words-per-second
- three alternative DECLARE lines, each one you consider stronger than the one you used

Then ask: proceed, revise, or change the idea. **Wait for an answer.** Everything after
this point spends credits.

On approval: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py gate <dir> --name script --status approved`.
If the user is away, deliver the script, record the gate as `pending`, and stop.
