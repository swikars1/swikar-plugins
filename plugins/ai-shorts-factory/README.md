# AI Shorts Factory

Turn a rough idea into a finished, spec-compliant 9:16 YouTube Short. Everything except
pressing publish.

```
rough idea
   ↓  shorts-brief      validated concept, scored against 3 criteria      free
   ↓  shorts-script     115–125 words, timecoded            ← GATE 1     free
   ↓  shorts-shotlist   22–28 shots, every prompt written                free
   ↓  shorts-visuals    plates + one still per shot         ← GATE 2     credits
   ↓  shorts-motion     one clip per shot                                credits
   ↓  shorts-audio      voiceover + music + timed SFX                    credits
   ↓  shorts-assemble   retime, captions, cut, mix, normalise, QC        free
   ↓  shorts-package    title, description, tags, thumbnail              free
finished MP4 + metadata
```

`make-short` runs all eight. Every stage also runs standalone.

## What you need

**Required — the Higgsfield connector.** Stages 4, 5 and 6 generate media through it.
This plugin declares it, so installing the plugin should offer to connect it. If it does
not, add it by hand: Settings → Connectors → Add custom connector → name `Higgsfield`,
URL `https://mcp.higgsfield.ai/mcp`, then authorise.

You need an active Higgsfield subscription. **Every MCP generation consumes credits, even
on unlimited plans** — unlimited applies to the web app, not to agent access. A full video
is roughly 30 image generations plus 25 video generations plus audio, so budget
accordingly and expect a higher tier to pay for itself quickly.

**Required — ffmpeg.** Already present in Claude's cloud sandbox. Verify with:

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/selftest.py
```

It builds a throwaway video from synthetic media and runs the whole edit chain, and should
print `SELFTEST PASS`. Run it once after installing. To also exercise the failure paths:

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/selftest.py --keep
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/regress.py
```

**Optional — a connected folder.** If you connect a folder from your computer in the Claude
desktop app, finished videos land there as well as in the chat.

**Not needed.** No API keys, no local software, no Premiere. The edit happens in ffmpeg
inside the sandbox.

## Skills

| Skill | Use it for |
|---|---|
| `make-short` | the whole thing, from a rough idea |
| `shorts-brief` | stress-test an idea before spending anything |
| `shorts-script` | write or rewrite the narration |
| `shorts-shotlist` | plan every shot and write every prompt |
| `shorts-visuals` | generate the plates and stills |
| `shorts-motion` | animate the stills into clips |
| `shorts-audio` | voiceover, music, sound design |
| `shorts-assemble` | cut, mix, caption, export, QC |
| `shorts-package` | title, description, tags, thumbnail, disclosure answers |

## Scripts

| Script | Purpose |
|---|---|
| `project.py` | scaffold, inspect, validate and record pipeline state |
| `retime.py` | rescale the timeline onto the real voiceover's clock |
| `captions.py` | script → burned-in ASS captions with numbers highlighted |
| `assemble.py` | shots + audio → finished 1080×1920 MP4 |
| `qc.py` | verify the export against spec before delivery |
| `selftest.py` | prove the ffmpeg chain works on this machine |
| `regress.py` | prove the failure paths behave (run after `selftest.py --keep`) |

## How state works

Every stage reads and writes one file: `project.json` in the video's folder. Nothing is
passed between skills in conversation. That is what lets you re-run a single stage, fix
one shot without redoing the rest, or resume days later in a fresh session.

```
shorts/001-street-dog-salon/
  project.json   plates/   images/   clips/   audio/   captions/   export/   logs/
```

Full schema in `references/pipeline.md`.

## The two gates

Deliberately only two, both placed where they save money.

1. **After the script.** The last free moment. A bad concept caught here costs nothing;
   caught after generation it costs a full video's credits.
2. **After the first three images.** Shots 1–3 decide retention, and the look they
   establish is inherited by everything after them.

`project.py check --stage motion` refuses to pass while gate 2 is unapproved.

## Running it

```
Make a short about a salon that restores filthy vintage sneakers
```

or a single stage:

```
/shorts-brief   is "cleaning the world's dirtiest carpet" a good short idea?
/shorts-assemble  re-render shorts/001 with punchier captions
```

## A note on policy

The pipeline is built to keep output on the right side of YouTube's inauthentic-content
policy, which de-monetizes mass-produced or minimally-varied uploads. `shorts-brief`
enforces a variation check against your previous video, and `shorts-package` writes the
altered-content disclosure answer. Neither substitutes for reading the policy yourself.

Publishing is not automated, by design. The upload is yours.

## References

- `references/pipeline.md` — stage contract and `project.json` schema
- `references/phases.md` — the six-phase formula and 52-second reference build
- `references/criteria.md` — the three-criteria scoring rubric
- `references/prompting.md` — consistency contract, prompt anatomy, debugging table
- `references/playbook.md` — the full manual this pipeline automates: niche teardown
  method, analytics decision tree, troubleshooting, and the human prompt library
