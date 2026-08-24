---
name: make-short
description: >
  This skill should be used when the user wants to create a complete AI YouTube
  Short from a rough idea — "make a short about X", "turn this idea into a video",
  "run the whole pipeline", "make me a video about a dog salon", "/make-short".
  It orchestrates all eight stages (brief, script, shot list, images, clips, audio,
  assembly, packaging) end to end, pausing at two approval gates. Use this when the
  user wants the finished video rather than a single stage.
metadata:
  version: "0.1.0"
---

# make-short — the orchestrator

Run the full pipeline from a rough idea to a finished, spec-compliant 9:16 MP4.
Everything except publishing to YouTube.

## Before anything else

1. **Check the Higgsfield connector is live.** Look for tools whose names contain
   `higgsfield`. If none are present, stop and tell the user:
   > "I need the Higgsfield connector. In Claude, go to Settings → Connectors →
   > Add custom connector, name it Higgsfield, and paste `https://mcp.higgsfield.ai/mcp`,
   > then authorise it. Note that MCP generations always consume credits, even on
   > unlimited plans."
   Stages 1–3 and 8 still work without it — offer to run those and stop before generation.
2. **Read `${CLAUDE_PLUGIN_ROOT}/references/pipeline.md`** for the stage contract and the shape of `project.json`.
   `${CLAUDE_PLUGIN_ROOT}/references/playbook.md` is the full manual behind this pipeline —
   niche teardown method, analytics decision tree, troubleshooting. Consult it when a
   decision is not covered by a stage skill, or when the user asks *why* a rule exists.
3. **Pick a project directory.** Default `./shorts/<NNN>-<slug>/` relative to the working
   directory. If the user has a folder connected from their computer, put it there instead.
4. **Scaffold it:**
   `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py init <dir> --slug <slug>`

## The run

Invoke each stage skill in order. Each one reads and writes `project.json`, so a stage
can be re-run alone at any time without redoing the others.

| # | Stage skill | Produces | Costs credits |
|---|---|---|---|
| 1 | `shorts-brief` | validated concept, scored against the 3 criteria | no |
| 2 | `shorts-script` | timecoded script, 115–125 words | no |
| 3 | `shorts-shotlist` | 22–28 shots, every image and motion prompt written | no |
| 4 | `shorts-visuals` | reference plates + one still per shot | **yes** |
| 5 | `shorts-motion` | one animated clip per shot | **yes** |
| 6 | `shorts-audio` | voiceover, music bed, timed SFX | **yes** |
| 7 | `shorts-assemble` | retime to VO, captions, edit, mix, export, QC | no |
| 8 | `shorts-package` | title, description, tags, thumbnail, disclosure answers | no |

## The two gates

Stop and wait for a human answer at exactly these two points. Do not proceed past a
gate on your own judgement, and do not add gates elsewhere.

**Gate 1 — after the script (stage 2).** Show the full timecoded script and the concept
scores. Ask whether to proceed, revise, or change the idea. Everything before this point
is free; everything after it costs credits, so this is where a bad idea gets caught.
Record it: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py gate <dir> --name script --status approved`.

**Gate 2 — first look (during stage 4).** Generate the reference plates plus the first
three shots ONLY, deliver them with `SendUserFile`, and ask whether the look is right.
Shots 1–3 decide retention, so they are worth the extra round trip. On approval, record
`--name first_look --status approved` and generate the remaining shots. On rejection,
change one variable and regenerate those three — never bulk-generate against an
unapproved look.

If the user has said they are stepping away, do not stall at a gate indefinitely: run
everything up to the gate, deliver the artefacts, and stop there with a clear statement
of what is waiting for them.

## Running unattended

If the user explicitly asks for no interruptions, skip both gates but still deliver the
script and the first three images as they are produced, so the run is auditable. Say
plainly in the final summary that the gates were skipped.

## Resuming and partial runs

- `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py show <dir>` — full current state
- `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py check <dir> --stage <stage>` — whether a
  stage can run, and what is missing if not

To resume an interrupted run, read `stage_complete` in `project.json` and start at the
first stage not listed. Never redo a completed generation stage — those cost money.

## Finishing

Deliver with `SendUserFile`: the final MP4, the thumbnail, and the metadata file. If a
folder from the user's computer is connected, also commit the MP4 and thumbnail there
with `device_commit_files` and say where they landed.

Close with: runtime, shot count, credits spent (from `credits_spent`), the QC result, and
the one thing you would change on the next video. Then remind them the pipeline stops at
publishing — the upload itself is theirs to do.
