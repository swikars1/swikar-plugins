# Pipeline contract

## The single source of truth

Every stage reads and writes exactly one file: `<project-dir>/project.json`. Nothing is
passed between skills in conversation. That is what lets any stage run standalone, be
re-run after a fix, or resume days later in a fresh session.

Never hand-edit `project.json` for stage bookkeeping — use `scripts/project.py` so the
validation stays honest.

## Directory layout

```
shorts/001-street-dog-salon/
  project.json          <- all state
  plates/               ENV-01.png SUB-01.png OPR-01.png TOOL-01.png STY-01.png
  images/               S01.png … S25.png
  clips/                S01.mp4 … S25.mp4
  audio/                vo.wav  music.wav  sfx/*.wav
  captions/             captions.ass
  export/               <slug>-final.mp4  thumbnail.png  metadata.md
  logs/                 assemble.log
```

All paths stored in `project.json` are **relative to the project directory**. The scripts
resolve them; absolute paths also work but do not survive being moved.

## project.json shape

```json
{
  "schema_version": "1.0",
  "slug": "001-street-dog-salon",
  "stage_complete": ["brief", "script"],
  "gates": { "script": "approved", "first_look": "pending" },

  "spec": {
    "target_seconds": 52, "hard_cap_seconds": 59,
    "width": 1080, "height": 1920, "fps": 30,
    "loudness_lufs": -14.0, "true_peak_db": -1.0
  },

  "channel": {
    "premise": "…",
    "voice_id": "…",          // THE lock. Copy forward from the previous video.
    "title_pattern": "…",
    "consistency_contract": "…"
  },

  "brief": {
    "subject": "…", "before_state": "…", "after_state": "…",
    "absurd_constraint": "…", "the_number": "4,000 tangles",
    "predicted_top_comment": "…",
    "scores": { "relatability": 5, "emotional_hook": 5, "completion_compulsion": 4 },
    "phase_map": { "DECLARE": "…", "ASSESS": "…", "ISOLATE": "…",
                   "PROCESS": "…", "BUILD": "…", "REVEAL": "…" },
    "loop_device": "…",
    "variation_axes": ["subject", "reveal device"]
  },

  "script": {
    "target_seconds": 52, "word_count": 118,
    "lines": [ { "in": 0.0, "out": 2.7, "phase": "DECLARE", "text": "…" } ]
  },

  "plates": [ { "id": "ENV-01", "file": "plates/ENV-01.png", "prompt": "…" } ],

  "shots": [
    {
      "id": "S01", "phase": "DECLARE",
      "in": 0.0, "out": 2.7, "duration": 2.7,
      "shot_type": "MCU", "action": "…", "camera": "slow push in",
      "plates": ["ENV-01", "OPR-01"],
      "image_prompt": "…", "motion_prompt": "…",
      "image_file": "images/S01.png",
      "clip_file": "clips/S01.mp4",
      "trim_start": 0.8,
      "still_zoom": 1.12,
      "include": true
    }
  ],

  "audio": {
    "vo": "audio/vo.wav", "music": "audio/music.wav",
    "vo_gain_db": 0, "music_gain_db": -20,
    "voice_id": "…",          // what THIS video used; channel.voice_id is the lock
    "sfx": [ { "file": "audio/sfx/snip1.wav", "at": 37.2, "gain_db": -8, "label": "scissors" } ]
  },

  "assembly": { "caption_file": "captions/captions.ass",
                "output": "export/001-street-dog-salon-final.mp4",   // <slug>-final.mp4
                "timeline_seconds": 52.0, "rendered_seconds": 52.1,
                "drift_seconds": 0.1,
                "retimed_to_vo": { "vo_seconds": 51.6, "scale": 1.004,
                                   "timeline_seconds": 52.0 } },

  "package": { "title": "…", "description": "…", "tags": ["…"],
               "thumbnail": "export/thumbnail.png",
               "made_for_kids": false, "altered_content": true },

  "credits_spent": [ { "stage": "visuals", "model": "soul", "count": 31, "credits": 124 } ]
}
```

### Field notes

- **`duration`** is authoritative for the edit. `in`/`out` are for reading and for placing SFX.
- **`trim_start`** is where inside the generated clip the usable window begins. Generate
  ~5s clips and pick the cleanest second or two.
- **`still_zoom`** is the end zoom for a shot with no clip. 1.12 is a slow, invisible push.
  Raise it for a more obvious move; 1.0 disables motion entirely.
- **`include: false`** drops a shot from the edit without deleting its work. `project.py
  check` and `assemble.py` both ignore excluded shots, so the totals always agree.
- **`id` and `duration` are mandatory on every shot.** Everything else has a safe default.
- **`clip_file: null`** with an `image_file` present is a legitimate, finished state — the
  assembler makes a still shot with a digital push. Prefer it over a broken clip.

## Stage requirements

| Stage | Needs | Produces | Credits |
|---|---|---|---|
| brief | — | `brief` | no |
| script | `brief` | `script`, gate 1 | no |
| shotlist | `brief`, `script` | `plates`, `shots` with prompts | no |
| visuals | `shots` | plate files, `image_file` per shot, gate 2 | yes |
| motion | `shots` + all images + gate 2 approved | `clip_file`, `trim_start` | yes |
| audio | `script` | `audio.*` | yes |
| assemble | `shots`, `audio` | retime, captions, `export/*.mp4` | no |
| package | `brief`, `script` | `package`, `metadata.md`, thumbnail | no |

`audio` depends only on `script`, so it can run in parallel with `visuals` and `motion`.

## Scripts

| Script | Purpose |
|---|---|
| `project.py init/show/check/set/gate` | scaffold, inspect, validate, record progress |
| `retime.py` | rescale shots, script lines and SFX onto the real voiceover's clock |
| `captions.py` | script lines → burned-in ASS captions, numbers highlighted |
| `assemble.py` | shots + audio → finished 1080×1920 MP4 |
| `qc.py` | verify the export against spec |
| `selftest.py` | prove the ffmpeg chain works on this machine, with synthetic media |
| `regress.py` | prove the failure paths behave (needs `selftest.py --keep` first) |

Run `selftest.py` once after installing, and again any time assembly starts failing for
no obvious reason — it isolates whether the problem is the pipeline or the media.

## One clock

The script's timecodes, the shot durations and the SFX marks must all describe the same
timeline as the actual voiceover — otherwise the burned captions and every sound effect
drift, and a long read is cut off mid-sentence.

`retime.py` is what reconciles them. It measures the generated voiceover and rescales
shots, script lines and SFX marks by a single factor. Run it after `shorts-audio` and
before `captions.py`; `assemble.py` refuses to run if the voiceover overruns the picture,
and `captions.py` warns if it was never retimed.

## Gates

Two, and only two.

1. **`script`** — after stage 2. Last free moment. Approve, revise, or change the idea.
2. **`first_look`** — inside stage 4, after the plates and shots 1–3. Approve the look
   before bulk generation.

`project.py check --stage motion` refuses to pass while `first_look` is not `approved`.
That is deliberate: it is the guard that stops a bad look becoming twenty-five paid clips.
