---
name: shorts-visuals
description: >
  This skill should be used when the user wants the still images for a short-form video
  generated — "generate the images", "make the visuals", "create the stills",
  "/shorts-visuals". It generates reference plates then one image per shot through the
  Higgsfield connector, enforcing visual consistency and running a QA checklist on every
  output. Includes the pipeline's second approval gate after the first three shots.
  Use as stage 4 of make-short or standalone against an existing shot list.
metadata:
  version: "0.1.0"
---

# shorts-visuals — plates and stills

Generate the images. This stage spends credits, so it is deliberately ordered to fail
cheap: plates first, then three shots, then a gate, then the rest.

## Preconditions

1. `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py check <dir> --stage visuals`
2. Confirm the script gate is `approved`. If not, stop — do not spend on an unapproved script.
3. Confirm Higgsfield tools are available (names contain `higgsfield`). If not, tell the
   user to add `https://mcp.higgsfield.ai/mcp` as a custom connector and stop.

## Discovering the connector's tools

Tool names and parameters change as Higgsfield ships. **Do not assume a signature.**
List the available `higgsfield` tools and read their schemas before the first call. Look
for the tool that generates images, the one that lists models, and the one that reports
credit balance. Adapt the calls below to what actually exists.

Check the credit balance before starting and estimate the run: roughly one generation per
plate plus one per shot, plus retries. Tell the user the estimate. If the balance looks
short, say so before spending rather than stalling halfway.

## Model selection

| Need | Model |
|---|---|
| Photoreal hero shots, character consistency | Soul |
| Fast iterations with tight reference control | Nano Banana |
| Consecutive beats that must match | Popcorn |
| Accurate text in frame (labels, the BEFORE Polaroid) | GPT Image |
| Elaborate scenes with many specified elements | Seedream |
| Cheap utility images and tests | FLUX / Recraft |

Use a cheap model for tests and the good model for finals. Set aspect ratio **9:16 per
generation** — it is not global and it varies by model.

## Step 1 — Plates

Generate in this order: `ENV-01` (empty, no subject) → `STY-01` → `SUB-01` → `OPR-01` →
tools. Save into `<dir>/plates/`. Register each in `project.json` under `plates`.

Do not proceed until the environment plate is right. Everything downstream inherits it.

## Step 2 — Shots 1, 2, 3 only

For each: feed the relevant plates as reference images, paste the consistency contract,
send the seven-block prompt, generate ~4 variations, pick the best.

**Spend three to five times as long on shot 1 as on any other shot.** Retention is decided
in the first three seconds. If shot 1 came back as a plain establishing shot, regenerate
it as a device shot.

## GATE 2 — first look

Deliver the plates and the three images with `SendUserFile`. Ask whether the look is
right. **Wait.**

On approval: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py gate <dir> --name first_look --status approved`, then continue.
On rejection: change **one** variable and regenerate those three. Never bulk-generate
against an unapproved look, and never rewrite a whole prompt after one bad result — you
learn nothing and burn credits.

Single-variable fixes:

| Problem | Change only this |
|---|---|
| Wrong mood | the lighting block |
| Wrong composition | the shot type + framing block |
| Subject drifts between shots | strengthen the subject reference image |
| Too clean, too "AI" | add wear: scuffs, dust, uneven surfaces, worn edges |
| Too busy | delete the least important noun in the environment block |
| Garbled text in frame | add "no text" to negatives, or switch to GPT Image |

## Step 3 — The remaining shots

Generate the rest. After each, run the QA checklist and regenerate anything that fails:

- hands: correct finger count, natural joints, plausible grip
- anatomy: no extra limbs, no fused objects
- text: nothing garbled
- continuity: same room, same light direction, same palette as neighbouring shots
- subject identity: reads as the same subject as the previous shot
- scale logic and shadow direction consistent
- safe areas: nothing critical in the top 15% or bottom 20%
- shot 1 and the final shot rhyme visually

## Recording

Save images as `<dir>/images/<SHOT_ID>.png`. Write `image_file` (relative path) onto each
shot, and append `{stage, model, count, credits}` to `credits_spent`. Then
`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py set <dir> --stage visuals`.

## Output to the user

A contact sheet if you can build one, otherwise the plates plus the first three images.
Report: images generated, retries needed, credits spent, and any shot you could not get
right — flagging it now is better than discovering it in the edit.
