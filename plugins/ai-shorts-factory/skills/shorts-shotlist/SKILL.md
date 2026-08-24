---
name: shorts-shotlist
description: >
  This skill should be used when the user needs a shot list or storyboard for a short
  video — "build the shot list", "storyboard this", "write the image prompts",
  "/shorts-shotlist". It converts a timecoded script into 22-28 fully specified shots,
  each with a shot type, camera move, a complete 7-block image prompt and a 4-block
  motion prompt, plus the reference plates needed for visual consistency. Use as stage 3
  of make-short or standalone to plan generations before spending credits.
metadata:
  version: "0.1.0"
---

# shorts-shotlist — script to fully-specified shots

Write every prompt before opening a generator. Generating without a shot list is how
people burn hundreds of credits and end up with forty unusable images.

## Run

1. `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py check <dir> --stage shotlist`
2. Read `${CLAUDE_PLUGIN_ROOT}/references/prompting.md` — prompt anatomy, the consistency contract, shot vocabulary.
3. Read `${CLAUDE_PLUGIN_ROOT}/references/phases.md` — per-phase camera behaviour.

## Step 1 — Write the consistency contract

One contract per video, pasted into every image prompt. Derive it from the brief:

```
- Location:  [one sentence naming the space]
- Lighting:  [source + direction + quality + colour temperature]
- Grade:     [palette, contrast, grain]
- Surfaces:  [3-5 specific materials present in the room]
- Camera baseline: [focal length] lens, [aperture]   <- overridden per shot
- Do not include: [things that must never appear]
```

Everything except the camera line must be **byte-identical** in every prompt. That
identity is what makes twenty-five separate generations read as one film. Focal length
and aperture change with shot type: 24mm f/5.6 WIDE, 35mm f/2.8 MS/MCU, 50mm f/4 CU,
100mm macro f/4 XCU/MACRO, 50mm f/8 TOP.

## Step 2 — Identify the plates

List every physical element appearing in more than one shot. These become reference
plates generated before anything else:

| Plate | What it is |
|---|---|
| `ENV-01` | the empty space, **no subject present**, correct lighting |
| `SUB-01` | the hero subject, neutral pose, plain background |
| `OPR-01` | the hands/gloves/sleeves doing the work |
| `TOOL-NN` | each significant instrument on a clean surface |
| `STY-01` | a pure look reference — palette and light, no content |

Generate the environment plate first and empty. A clean empty room is far easier to keep
consistent, and it anchors everything else.

## Step 3 — Build the shots

One row per cut. Target 22–28 shots summing to the script's target runtime.

Rules that are not negotiable:

- **Never two consecutive shots of the same type.** WIDE → XCU → MCU is the natural rhythm.
- **Every phase gets at least one XCU or MACRO.** Detail is what sells "made by hand".
- **At least one TOP (overhead) shot** in the video.
- **Shot 1 must be a device shot** — a physical prop held or placed in the foreground
  (a Polaroid, a display stand, a cloth being pulled back), never a plain establishing wide.
  It adds a foreground layer that reads as depth, gives the motion model something concrete
  to animate, and creates the prop you call back in REVEAL.
- Durations 1.2–3.5s, except the final reveal which may run to 4s.
- Accelerate: ~2.7s in DECLARE, ~2.0s through ISOLATE and PROCESS, ~1.6s in BUILD, then
  release to ~2.7s in REVEAL.

Shot vocabulary — use only these: `XCU CU MCU MS WIDE OTS TOP MACRO`.

## Step 4 — Write both prompts for every shot

**Image prompt — seven blocks, in order:**

```
1. shot type + framing        5. lighting
2. subject + physical state   6. camera / lens
3. action or pose             7. grade + negatives
4. environment
```

Describe, never instruct. Nouns and materials over adjectives. Specify the exact number
of hands — hands are the number one failure point. Keep under 120 words; past that the
model starts silently dropping elements.

**Motion prompt — four blocks:**

```
SUBJECT MOTION:  one simple continuous motion
CAMERA MOTION:   one slow move, or "the camera remains completely static"
AMBIENT MOTION:  dust, steam, water, hair, fabric, light — the free realism
CONSTRAINTS:     no cuts, no scene changes, no morphing, subject stays in frame,
                 lighting does not change, hand and object count does not change
```

One motion idea per clip. Asking for subject motion *and* camera motion *and* an action
is what produces morphing. Never ask for a cut. Avoid walking, running, jumping.

## Step 5 — Write it out

Write `plates` and `shots` into `project.json`. Every shot needs at minimum:
`id, phase, in, out, duration, shot_type, action, camera, plates, image_prompt,
motion_prompt, still_zoom`. See `${CLAUDE_PLUGIN_ROOT}/references/pipeline.md` for the full field list.

Then `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py set <dir> --stage shotlist`.

## Output to the user

A compact table — id, phase, duration, shot type, one-line action — plus the consistency
contract and the plate list. Do not print all 25 full prompts into the chat; they live in
`project.json`. Show two as samples so the user can judge the quality.
