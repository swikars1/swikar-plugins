---
name: shorts-assemble
description: >
  This skill should be used when the user wants clips, voiceover and music cut together
  into a finished video — "assemble the video", "edit it together", "render the final
  cut", "burn the captions", "/shorts-assemble". It generates a caption file, runs the
  ffmpeg edit engine to trim, concatenate, mix and normalise, then QCs the export against
  spec. Use as stage 7 of make-short or standalone once clips and audio exist.
metadata:
  version: "0.1.0"
---

# shorts-assemble — cut, mix, caption, export

Deterministic. No generation, no credits. Three scripts do the work; your job is to check
their output and fix what they surface.

## Preconditions

`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py check <dir> --stage assemble`

It verifies every shot has a clip or a still, that every shot has an id and a duration,
that a voiceover is registered, and that the timeline is between 30s and the 59s hard cap.
It also notes whether the project has been retimed to the voiceover yet. Fix what it reports before continuing —
these are cheap failures to catch here and expensive ones to catch after a render.

## Step 1 — Retime to the actual voiceover ⚠️

The script was written to a target runtime, but the generated read never lands exactly on
the scripted timecodes. Left alone, that gap desyncs the captions and every sound effect,
and a long read gets truncated mid-sentence.

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/retime.py <dir>
```

It measures the voiceover and rescales the shots, the script line timings and the SFX marks
onto one clock. Add `--dry-run` to see the numbers first.

If it refuses because the mismatch is over 18%, do not force it — scaling that far wrecks
the cut rhythm. Fix the cause instead: narration too long means cutting words from the
script and regenerating the voiceover; too short means adding shots or lengthening REVEAL.

Skip this step **only** if the voiceover was recorded to the exact scripted timings.

## Step 2 — Dry run

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/assemble.py <dir> --dry-run
```

Prints the timeline shot by shot with the source each will use. Read it. A shot showing
`MISSING`, or a total that surprises you, is a problem to solve now.

## Step 3 — Captions

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/captions.py <dir> [--chunk 3] [--accent FFD400]
```

Splits each script line into 2–4 word cards, spreads them across the line's timecode, and
colours numbers in the accent. Numbers are the hook of this format, so they get their own
colour. Output sits clear of the top 15% title zone and bottom 20% UI zone automatically.

Use `--chunk 2` for a punchier feel, `--chunk 4` for calmer. `--no-highlight` turns off
the number colouring.

## Step 4 — Assemble

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/assemble.py <dir> [--preset medium]
```

What it does:

1. Normalises every shot to 1080×1920 / 30fps at its exact scripted duration. A clip is
   trimmed from `trim_start`; a still gets a slow zoompan push (`still_zoom`, default 1.12)
   — a free, artefact-free camera move.
2. Concatenates the segments.
3. Mixes audio: voiceover, plus music sidechain-ducked under the voice, plus SFX delayed
   to their timestamps, through a limiter.
4. Burns the caption file.
5. Normalises to the target LUFS and encodes H.264 / AAC 320k with faststart.

`--preset veryfast` for a quick look, `--preset slow` for the final. `--no-captions` to
skip burn-in. Full ffmpeg output lands in `<dir>/logs/assemble.log` — read it if anything
looks wrong.

## Step 5 — QC

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/qc.py <dir>
```

Checks duration against the cap, resolution, aspect, fps, codecs, pixel format, measured
integrated loudness and true peak. Exit code 2 means something failed. Do not deliver a
video that fails QC — fix it and re-render.

## Step 6 — Watch it

Extract frames and actually look at them before declaring success:

```
ffmpeg -ss 1 -i <dir>/export/<slug>-final.mp4 -frames:v 1 /tmp/f1.png -y
```

Check at minimum: the first frame, one mid-video frame, the last frame. Then compare the
first and last — they should rhyme. If they do not, the loop is broken and the video will
not earn its re-watches.

## Common problems

| Symptom | Cause | Fix |
|---|---|---|
| Over the 59s cap | script overran | trim shot durations, or cut a PROCESS shot |
| Captions not burned | no caption file | run `captions.py` first |
| Captions unreadable | font missing on this machine | pass `--font` with an installed font |
| Refuses: "voiceover is Ns but the timeline is Ns" | script and picture on different clocks | run `retime.py` |
| Warns: voiceover much shorter than the picture | over-long shot list | run `retime.py`, or cut shots |
| Captions drift from the voice | assembled without retiming | run `retime.py`, then `captions.py` again |
| Music drowns the voice | `music_gain_db` too high | lower it toward −24 |
| Clip has too little footage | `trim_start` too late | the engine falls back to the tail automatically; set a smaller `trim_start` |
| Shots do not match each other | different models, no unified grade | regenerate with plates, or add a grade pass |

## Output to the user

Deliver the MP4 with `SendUserFile`. Report runtime, shot count, how many shots were
stills rather than clips, the QC result, and anything you noticed watching the frames.
Say plainly if you think a shot should be regenerated before this goes out.
