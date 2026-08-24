---
name: shorts-audio
description: >
  This skill should be used when the user needs narration, music or sound effects for a
  short video — "generate the voiceover", "make the audio", "add sound effects",
  "/shorts-audio". It produces a deadpan voiceover, a ducked music bed and a set of
  timed discrete SFX through the Higgsfield connector, and registers them with timings
  in project.json for the assembler. Use as stage 6 of make-short or standalone.
metadata:
  version: "0.1.0"
---

# shorts-audio — voiceover, music, sound design

Audio is where AI video usually gives itself away — not because the sound is bad but
because there is none. Real footage has texture. This stage adds it.

## Preconditions

1. `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py check <dir> --stage audio`
2. Higgsfield tools present. Its Audio capability covers voiceover, voice cloning, voice
   change and dubbing; music and SFX generation are also exposed. List the tools and read
   their schemas rather than assuming.

## Step 1 — Voiceover

**Voice choice matters more than anything else here, and it must never change between
videos.** The voice is the only continuous element across the channel.

The canonical home is **`channel.voice_id`**. Before generating: read `channel.voice_id`
in this `project.json`; if it is null, read it from the most recent sibling project folder
and copy it in. Only pick a new voice if none exists anywhere. After generating, write the
voice you used to **both** `channel.voice_id` and `audio.voice_id` — `channel` is the lock,
`audio` is the record of what this particular video used.

Criteria: deadpan and matter-of-fact, like a technician documenting a procedure. Lower
pitch — it reads as authoritative and cuts through phone speakers. Pace around 2.4 words
per second. A cloned custom voice is worth setting up: it gives the channel a voice no
other channel has, which is a real originality signal.

Direction to pass with the script:

> Deadpan and matter-of-fact. No excitement, no upspeak, no influencer energy. The content
> is absurd; the delivery must not acknowledge it. Land firmly on every number and unit of
> measurement — those are the only words that get emphasis. A short beat after the opening
> declaration, a longer beat before the final line, no pauses elsewhere. Flat energy
> throughout; do not build, do not sell the ending.

Generate the whole script as **one continuous take** — prosody across a full read is much
better than stitched lines. Also generate individual lines for anything you may need to
retime. Save as `<dir>/audio/vo.wav` (WAV where the tool offers it).

If REVEAL was written silent, do not generate narration for it.

## Step 2 — Music

One instrumental bed, no vocals, ambient or minimal. It should build subtly and peak at
the REVEAL, and end cleanly on the last frame so the video loops without a musical seam.
Save as `<dir>/audio/music.wav`.

The assembler ducks it under the voice automatically via sidechain compression, so
generate it at a normal level and set `music_gain_db` (default −20).

## Step 3 — Sound design — the highest-leverage part of this stage

**Every visible physical interaction gets a discrete sound.** Aim for 8–15 in a 52-second
video. Walk the shot list and place them:

| On screen | Sound |
|---|---|
| tool touches subject | contact click or scrape |
| water | splash, drip, pour, drain |
| cloth, fur, hair | rustle, brush stroke |
| metal instrument | ting, snip, clink |
| machine | motor spin-up, spin-down |
| a measurement taken | one soft beep or click |
| the reveal | riser into a single impact, then let the music breathe |

Add a soft whoosh on roughly **one cut in four** — not every cut, which becomes exhausting.

Save each to `<dir>/audio/sfx/` and register with its timestamp.

## Step 4 — Register everything

Write into `project.json`:

```json
"audio": {
  "vo": "audio/vo.wav",
  "music": "audio/music.wav",
  "vo_gain_db": 0,
  "music_gain_db": -20,
  "voice_id": "<the voice you used — also write it to channel.voice_id>",
  "sfx": [{"file": "audio/sfx/snip1.wav", "at": 37.2, "gain_db": -8, "label": "scissors"}]
}
```

`at` is seconds from the start of the video and must line up with the shot it belongs to —
read the shot `in` times to place them. Then `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py set <dir> --stage audio`.

**How the assembler actually mixes.** It applies the static gains you set here
(`vo_gain_db`, `music_gain_db`, each SFX `gain_db`), sidechain-ducks the music under the
voice, runs a limiter, and normalises the **master** to −14 LUFS with a −1 dBTP ceiling.
It does **not** measure or normalise individual stems.

That means stem levels are your responsibility. Generate the voiceover at a normal,
consistent level and leave `vo_gain_db` at 0. Start music at −20 and SFX at −8, then adjust
after listening. If the voice sits too low against the music, lower `music_gain_db` toward
−24 rather than raising the voice — the master normalisation will bring the whole mix up.

## Output to the user

Voice used (and that it is now locked for the channel), VO duration versus the script
target, number of SFX placed, credits spent. Deliver the voiceover file so they can hear
it before it is baked into the edit.
