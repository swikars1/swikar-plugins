---
name: shorts-motion
description: >
  This skill should be used when the user wants still images animated into video clips —
  "animate the images", "generate the clips", "turn the stills into video", "/shorts-motion".
  It animates each shot through the Higgsfield connector using restrained, single-idea
  motion prompts, QAs every clip for morphing and scene changes, and falls back to a
  digital push on the still when a clip will not work. Use as stage 5 of make-short or
  standalone against generated images.
metadata:
  version: "0.1.0"
---

# shorts-motion — stills to clips

Animate each shot. The goal is plausible, restrained motion — not a demo reel.

## Preconditions

1. `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py check <dir> --stage motion`
2. The `first_look` gate must be `approved`. The check enforces this; do not override it.
3. Higgsfield tools present. List them and read their schemas — do not assume signatures.

Report the credit estimate before starting: video generation costs far more per unit than
images, and it varies by model, resolution and duration.

## Model selection

| Shot contains | Model |
|---|---|
| An animal or person | Seedance — best realistic motion and expression |
| A long take, or shots needing continuity | Kling |
| A directed camera move or VFX | Higgsfield DOP |
| A controlled state change (first frame → last frame) | Wan |
| A hero shot worth the spend | Veo / Sora |
| Diegetic sound helping the shot | Grok Imagine |

Cheap models for utility shots. Save the expensive ones for shots 1–3 and the reveal.

## Generation rules

**Generate longer than you need.** Ask for ~5 seconds even when the shot is 2.0s. That
gives you a clean window to trim to, and `trim_start` in `project.json` is how you pick it.
Set `trim_start` to the beginning of the cleanest continuous second, not always 0.

**One motion idea per clip.** Subject motion *or* camera motion, plus ambient. Three
simultaneous requests is what produces morphing.

**Slow beats fast.** Slow push-ins and slow pans survive; fast moves expose artefacts.

**Never ask for a cut.** The model will produce a scene change mid-clip and you lose the shot.

**Avoid locomotion.** Walking, running and jumping are where AI video visibly breaks.
Favour micro-motion: breathing, blinking, steam, water, dust, fabric, hair, light flicker.
These sell "real" cheaply and almost never fail.

**Start mid-action.** Hands should already be in contact with the object, so the model
does not have to invent an approach.

Per-phase camera behaviour: slow push-in in DECLARE; static or slow tilt in ASSESS; static
macro drift in ISOLATE; slow overhead push in PROCESS; snap zooms allowed only in BUILD;
slow pull-back in REVEAL. **At most two showy moves in the whole video** — restraint reads
as production value.

## QA every clip

- no morphing of the subject mid-clip
- no scene change or cut inside the clip
- hands and tools stay coherent for the full duration
- motion continuous, not stuttering or looping
- subject stays in frame
- at least one second of clean footage beyond the intended trim
- light direction unchanged from the source still

## When a clip will not work

Escalate in this order, one step at a time:

1. Simplify the motion prompt to a single idea
2. Reduce the requested duration
3. Switch model (Seedance ↔ Kling ↔ Wan)
4. Regenerate the *source image* with a composition that is easier to animate — subject
   more centred, less occlusion
5. **Accept the still.** Leave `clip_file` null and set `still_zoom` (default 1.12). The
   assembler will apply a slow digital push.

Step 5 is not a failure. A slow push on a beautiful still beats a mediocre AI clip every
time, and it costs nothing. Use it freely rather than burning credits on a shot that
keeps breaking.

## Recording

Save to `<dir>/clips/<SHOT_ID>.mp4`. Write `clip_file` and `trim_start` onto each shot.
Append the spend to `credits_spent`. Then `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py set <dir> --stage motion`.

## Output to the user

Clips generated, how many fell back to stills (and why), credits spent, retries. Deliver
two or three representative clips with `SendUserFile` — not all of them.
