# The AI Shorts Production Playbook

**A complete, repeatable system for building an AI-generated YouTube Shorts channel — from niche selection to upload to reading the algorithm.**

Format: YouTube Shorts, vertical 9:16, 48–55 seconds (52s reference build)
Primary toolchain: Higgsfield (images, video, audio) + ChatGPT/Claude (research, scripting) + any NLE (Premiere / CapCut / Resolve)
Last updated: August 2026

---

## Table of Contents

1. [How to use this document](#1-how-to-use-this-document)
2. [The core thesis: AI-enabled, not AI slop](#2-the-core-thesis-ai-enabled-not-ai-slop)
3. [Policy & monetization guardrails](#3-policy--monetization-guardrails)
4. [Stage 0 — Channel setup](#stage-0--channel-setup)
5. [Stage 1 — Niche selection & the teardown method](#stage-1--niche-selection--the-teardown-method)
6. [Stage 2 — The 6-Phase Formula](#stage-2--the-6-phase-formula)
7. [Stage 3 — Video ideation](#stage-3--video-ideation)
8. [Stage 4 — Scripting](#stage-4--scripting)
9. [Stage 5 — Shot list / storyboard](#stage-5--shot-list--storyboard)
10. [Stage 6 — The Visual Bible (consistency system)](#stage-6--the-visual-bible-consistency-system)
11. [Stage 7 — Image generation](#stage-7--image-generation)
12. [Stage 8 — Animating stills into clips](#stage-8--animating-stills-into-clips)
13. [Stage 9 — Audio: voiceover, SFX, music](#stage-9--audio-voiceover-sfx-music)
14. [Stage 10 — Edit assembly](#stage-10--edit-assembly)
15. [Stage 11 — Thumbnail & first frame](#stage-11--thumbnail--first-frame)
16. [Stage 12 — Upload & metadata](#stage-12--upload--metadata)
17. [Stage 13 — Reading the analytics](#stage-13--reading-the-analytics)
18. [Scaling: batching, series, and a weekly cadence](#scaling-batching-series-and-a-weekly-cadence)
19. [Troubleshooting reference](#troubleshooting-reference)
20. [Appendix A — Full prompt library](#appendix-a--full-prompt-library)
21. [Appendix B — Templates & checklists](#appendix-b--templates--checklists)
22. [Sources](#sources)

---

## 1. How to use this document

This is a **system**, not a tutorial. It is written so that any topic can be plugged into it. The output of each stage is the input to the next, so work in order the first time. Once you've done one full cycle, you'll only revisit Stages 3 → 13 per video.

**The dependency chain:**

```
Niche  →  Teardown  →  Formula  →  Idea  →  Script  →  Shot list
   →  Visual Bible  →  Images  →  Clips  →  Audio  →  Edit  →  Upload  →  Analytics
                                                                            ↓
                                                                    (feeds next Idea)
```

**Time budget for one video, once the channel exists:**

| Stage | First video | After 5 videos |
|---|---|---|
| Ideation | 30–45 min | 10 min |
| Scripting | 30 min | 15 min |
| Shot list | 20 min | 10 min |
| Image generation | 60–90 min | 40 min |
| Clip generation | 45–75 min | 35 min |
| Audio | 20 min | 10 min |
| Edit | 60–90 min | 40 min |
| Upload + thumbnail | 20 min | 10 min |
| **Total** | **~5.5 hours** | **~2.8 hours** |

If you find yourself finishing videos in well under two hours, check *why*. Sometimes it's genuine efficiency. More often it means you've stopped making creative decisions and started filling in a template — which is the thing Section 3 warns about. YouTube can't see your production time, but it can see the templated output that fast production tends to produce.

**Notation used throughout:**

- `[BRACKETS]` = a variable you replace
- **Prompt blocks** are copy-paste-ready. Fill the brackets before sending.
- ⚠️ = a step people commonly skip that causes the video to fail.

---

## 2. The core thesis: AI-enabled, not AI slop

The entire strategy rests on one distinction:

> **AI slop** = a template, run at volume, with the topic swapped. The human contribution is a variable in a string.
>
> **AI-enabled content** = AI is used as an extension of a human creative vision, producing an outcome that would not be feasible by traditional means. The structure, the idea, the script, the shot design, the edit rhythm and the taste calls are all human.

Practically, this means three commitments:

1. **You never replicate a channel.** You reverse-engineer its *structure* and apply that structure to a topic nobody has applied it to. YouTube does not reward duplicates; it rewards familiar structures wearing new clothes.
2. **You never ship a first-pass generation.** Every image and clip gets iterated until it's the best version of that shot, not the first acceptable one.
3. **Each video is materially different from the last** — different subject, different problem, different beats — even though the underlying formula is stable.

The formula is the skeleton. The skeleton is allowed to repeat. The flesh is not.

---

## 3. Policy & monetization guardrails

YouTube's **Inauthentic Content policy** (the successor to the old "repetitious content" rule) governs whether this content earns. ⚠️ Policy language changes; read the official page yourself (linked in Sources) before making decisions with money attached. As of this writing, read it as three tests your channel must pass:

| Test | What YouTube is asking | How you pass |
|---|---|---|
| **Material variation** | Is each upload substantively different from the others? | Different subject, different transformation, different script beats every time. Not a swapped noun. |
| **Original contribution** | Did a human add insight, perspective, or creative vision? | Your phase structure, your idea, your script, your edit. Document your process. |
| **Not mass-producible** | Could this be churned out at scale with no human input? | Your manual generation-and-iteration workflow is the answer. Keep it manual. |

**Key facts:**

- Using AI tools does **not** by itself disqualify a video from monetization. Generic-template mass production does.
- **Disclosure and monetization are separate obligations.** A video may require the "altered or synthetic content" disclosure *and* still be fully monetizable.
- In YouTube Studio's upload flow, under **Altered content**, answer **Yes** when your video realistically depicts people, places or events that didn't happen. Photoreal AI footage of a real-looking scene generally qualifies. Disclose — it costs you nothing and an undisclosed flag can cost you the channel.
- Select **"No, it's not made for kids"** unless it genuinely is. Content that lands in YouTube Kids loses comments, personalized ads and most revenue.

⚠️ **The single biggest channel-killer** is uploading 20 near-identical videos in week one because generation is cheap. Slow down. Quality-per-upload is the moat.

**Red flags to avoid:**

- Same opening shot / same VO cadence / same visual template on every upload
- Batch-uploading 5+ videos a day
- Zero human editing (raw generations stitched end to end)
- Reusing another channel's exact titles, hooks or thumbnails

---

## Stage 0 — Channel setup

**Goal:** a channel that YouTube does not classify as spam on day one.

### 0.1 The account

| Requirement | Why |
|---|---|
| An **established** Google account rather than one created minutes ago | Widely-reported creator experience, not a published YouTube rule: brand-new accounts that immediately start uploading appear to get less initial distribution. Cheap insurance — use an account you already have, or let a new one sit a week. |
| Some normal watch history on the account | Establishes the account as a real user |
| 2FA enabled | Required for many monetization features later; also protects the asset |
| Not previously strikes/terminated | A flagged account poisons a new channel |

If you only have a fresh account: create it, use it normally for a week (watch videos, subscribe to a few channels, like things), then start.

### 0.2 Naming the channel

Run the **Channel Name Prompt** (Appendix A.1). Rules for a good name:

- 2–3 words, one of which describes the *place or process*, not the topic ("Salon", "Lab", "Workshop", "Forge", "Clinic")
- Pronounceable and typeable — people search it
- Available as a handle. If `@name` is taken, append `real`, `hq`, `studio`, `daily`, or `official`
- Not a near-copy of your inspiration channel's name

### 0.3 Channel assets — what actually matters

| Asset | Priority | Notes |
|---|---|---|
| **Profile picture** | High | It appears on every Short. Make it a single high-contrast concept readable at 48px. A before/after split image works extremely well for transformation niches. |
| **Handle** | High | Must match the name |
| **Banner** | Low | Barely visible on Shorts traffic. Do it later. |
| **Channel description** | Low | 2 sentences is plenty. Do it later. |
| **Trailer / playlists** | Skip initially | Zero effect on Shorts distribution |

Generate the profile picture with the **Profile Picture Prompt** (Appendix A.2). Export at 1024×1024, upload, done. Budget: 10 minutes total for Stage 0 assets.

⚠️ Do not spend two hours on branding. Views come from videos. Branding matters at 10k subs, not at 0.

---

## Stage 1 — Niche selection & the teardown method

**Goal:** find a proven *structure*, then find an unclaimed *topic* to run it on.

### 1.1 Find inspiration channels

You are looking for channels with an unusual view-to-upload ratio. Search criteria:

- **Channel age:** under 12 months
- **Upload count:** under 60
- **Total views:** 20M+
- **Format:** Shorts, or short-form-native long-form
- **Signal:** the top video has 10×+ the views of the median video (means the *format* is carrying it, not the audience)

Where to look:
- YouTube search with filters: *This month* + *Under 4 minutes* + sort by view count
- The "Trending" Shorts shelf, scrolled with a fresh/incognito account
- Any Short that appears in your feed twice in a week — the algorithm is pushing it hard
- Sites that track fast-growing channels (Social Blade "top gainers")

Collect **3 channels** before proceeding. If you can only find one, you haven't looked hard enough — one sample gives you a copy, three samples give you a formula.

### 1.2 The teardown protocol ⚠️ (do not skip)

This is the highest-leverage 90 minutes in the entire system — a one-time cost you pay once per niche, not once per video. Most people skip it and then wonder why their video doesn't retain.

For each of the **3 most-viewed videos** on each inspiration channel, build a table. One row per scene. A "scene" = every cut.

| # | Timecode | Duration | Visual description | On-screen text | Script / VO line | Camera move | Audio event | Screenshot |
|---|---|---|---|---|---|---|---|---|
| 1 | 0:00–0:03 | 3.0s | Gloved hands hold up a Polaroid labelled "BEFORE" toward camera, salon blurred behind | BEFORE | "Today we are restoring the world's dirtiest dog." | slow push-in | whoosh + music start | ![](…) |
| 2 | … | | | | | | | |

**How to capture it efficiently:**

1. Download the video (or play at 0.25× speed)
2. Step frame-by-frame with `,` and `.` keys on YouTube
3. Note the timecode of every cut — this is the data that matters most
4. Screenshot each scene's most representative frame

**What you are extracting:**

- **Average scene duration** and how it changes across the video (it almost always accelerates)
- **Total scene count**
- **Where the hook resolves** (what second does the promise get restated?)
- **Script density** — words per second
- **The recurring sentence patterns** ("First, I…", "Each one is…", "Exactly [N] [unit]")
- **What the camera does** — is it static, slow push, macro, overhead?
- **Sound design cadence** — how often does a discrete SFX hit?

Do this for 9 videos total (3 channels × 3 videos). Budget ~15 minutes per video the first time, ~8 once you're fast — so 75–135 minutes in total. This sits **outside** the per-video time budget in Section 1.

### 1.3 Extract the formula

Paste your completed teardown tables into ChatGPT/Claude with the **Teardown Analysis Prompt** (Appendix A.3). You want it to return:

- The phase structure (what narrative beats appear, in what order)
- Duration of each phase as a % of total runtime
- Scene count per phase
- The script formula per phase (sentence patterns, not sentences)
- The recurring visual grammar per phase

⚠️ The AI will over-generalize. Argue with it. Point to specific rows in your table that contradict its summary. The output you keep should be one you could hand to a stranger and have them produce a structurally identical video.

### 1.4 The 3-Criteria Niche Filter

Any topic you consider must pass **all three**. If it fails one, discard it — do not try to force it.

#### Criterion 1 — Universal relatability

> No niche knowledge, prior interest, or context is required to understand what is happening within 2 seconds.

Food, pets, cleaning, repair, money, bodies, homes, everyday objects. **Not:** a specific game, a subculture, a profession, a fandom, anything requiring a term of art.

*Test:* Would your grandmother and a 14-year-old both instantly understand the first shot? If either one needs an explanation, it fails.

#### Criterion 2 — Emotional hook

> The video triggers a specific, nameable emotion. Absurdity is the strongest for this format, but not the only one.

| Emotion | Mechanism | Example framing |
|---|---|---|
| **Absurdity** | Irrational effort for a pointless outcome | "I measured every hair to exactly 4mm" |
| **Satisfaction** | Order imposed on chaos, ASMR-adjacent | Perfect alignment, clean peel, symmetry |
| **Disgust → relief** | A revolting before, a pristine after | Restoration, deep cleaning |
| **Awe / scale** | An impossible quantity | "All 99,000 of them" |
| **Tension** | A fragile thing that could break | One wrong move ruins it |

*Test:* Can you write the top comment in advance? ("This man is insane", "I did not expect that ending", "Why is this so satisfying"). If you can't predict the comment, there's no hook.

#### Criterion 3 — Completion compulsion

> A declared, verifiable goal is set in the first 3 seconds, and the viewer must watch to the end to see it fulfilled.

The declaration must be **specific and checkable**. "We're cleaning this dog" is weak. "We're removing every one of the 4,000 tangles in this dog's coat" is strong — the viewer wants to see the count honored.

*Test:* If the viewer swipes away at 70%, do they lose something? If not, it fails.

### 1.5 Choosing your topic

Work through this in writing:

1. **List 10 universally relatable domains.** (pets, food, shoes, cars, teeth, gardens, tools, furniture, clothes, phones)
2. For each, ask: **what transformation or process could be taken to an absurd extreme?**
3. For each surviving idea, write the **declaration sentence** you'd open with.
4. Score each against the 3 criteria, 1–5. **Anything scoring below 4 on any criterion is out.**
5. **Anti-competition check:** search YouTube for your topic + format. If a channel is already doing it well, pick something adjacent, not identical.

Use the **Niche Brainstorm Prompt** (Appendix A.4) to generate raw candidates, then filter them *yourself*. The filtering is the human contribution.

**Output of Stage 1:** one sentence describing your channel's premise, plus the phase formula table.

> Example output format: *"[CHANNEL] is a [fictional place/process] where [subject in bad state] arrives and leaves [transformed state], via a comically over-engineered process."*

---

## Stage 2 — The 6-Phase Formula

**Goal:** a repeatable retention architecture.

Derived from teardowns of high-performing transformation Shorts, the structure is:

### 2.1 The phases

| # | Phase | Job | Viewer's internal state |
|---|---|---|---|
| 1 | **DECLARE** | State the goal, specifically and absurdly | "Wait, what?" |
| 2 | **ASSESS** | Measure/inspect the subject — establish the problem quantitatively | "Oh, it's actually that bad" |
| 3 | **ISOLATE** | Attack one unit of the problem in extreme close detail | "They're doing this *one by one*?" |
| 4 | **PROCESS** | Time-lapse or montage of the bulk work | "This took forever" |
| 5 | **BUILD** | Reassembly / refinement — parts come together fast | "It's coming together" |
| 6 | **REVEAL** | The finished result, compared against the opening state | "Worth it." |

### 2.2 The timing map — the 52-second reference build

Every number in this playbook is calibrated to this one build. Change it if you like, but change it *consistently* — the word budget, scene count and shot list all derive from here.

| Phase | Start–End | Duration | % of video | Scenes | Avg scene | Words of VO |
|---|---|---|---|---|---|---|
| DECLARE | 0:00–0:05.4 | 5.4s | 10% | 2 | 2.7s | 12–14 |
| ASSESS | 0:05.4–0:14 | 8.6s | 17% | 4 | 2.2s | 19–23 |
| ISOLATE | 0:14–0:26 | 12.0s | 23% | 6 | 2.0s | 27–31 |
| PROCESS | 0:26–0:36 | 10.0s | 19% | 5 | 2.0s | 22–26 |
| BUILD | 0:36–0:44 | 8.0s | 15% | 5 | 1.6s | 17–21 |
| REVEAL | 0:44–0:52 | 8.0s | 16% | 3 | 2.7s | 8–12 |
| **Total** | | **52s** | 100% | **25** | **2.1s** | **target 115–125** |

**Scaling rules:**
- **Hard cap 59s** — at 60s you lose the Shorts placement. Build to 48–55s.
- Under 35s the phases compress badly; below 30s the structure does not work at all.
- **Cut rhythm accelerates, then releases:** open at 2.5–3.0s, tighten to ~2.0s through ISOLATE and PROCESS, hit the fastest cuts in BUILD at ~1.6s, then let REVEAL breathe — its final shot can run up to 4s.
- **VO pace:** ~2.4 words/second across the speaking sections. REVEAL is deliberately sparse (or silent), which is why the total lands near 115–125 words rather than 125.

### 2.3 The retention curve you're engineering

```
Retention
100% ┤██
     │████
 90% ┤██████▄▄
     │        ▀▀▀▀▄▄▄▄
 80% ┤                ▀▀▀▀▀▀▄▄▄▄▄▄▄▄▄▄▄▄
     │                                  ▀▀▀▄▄
 70% ┤                                       ▀▀▄___╱ ← re-watch bump
     └──┬────┬────┬────┬────┬────┬────┬────┬────┬──
       DEC  ASS  ISO  ISO  PRO  PRO  BLD  BLD  REV
```

Three engineered features:
1. **A near-vertical hold through 0–5s** — no dead air, no logo, no "hey guys". The declaration is the first sound.
2. **A shallow, monotonic decay** — every cut is a micro-reset of attention. This is why the ~2.1s average scene length matters more than any individual shot.
3. **A loop-back at the end** — the final frame should visually rhyme with the first frame, so the video loops seamlessly and re-watch inflates average-percentage-viewed above 100%.

### 2.4 Phase-by-phase script formulas

Use these as sentence *patterns*, not sentences.

**DECLARE**
```
"Today we [VERB] [ABSURDLY SPECIFIC QUANTITY/PRECISION] [OBJECT]."
Optional second line: "[STAKES OR CONSTRAINT]."
```
- Must contain a number or a precision claim
- Present tense, first person plural ("we") — pulls the viewer into the process
- No greeting, no channel name, no context

**ASSESS**
```
"First, [MEASUREMENT ACTION]."
"[SUBJECT] measures [NUMBER] [UNIT]."
"That's [COMPARISON THAT MAKES THE NUMBER FEEL BIG]."
```
- At least one hard number
- Introduce a tool (calipers, scale, ruler, UV light, microscope) — tools signal rigor and are visually specific

**ISOLATE**
```
"Each [UNIT] is [ACTION]ed one by one."
"[NUMBER] to go."
"This one is [PROBLEM DESCRIPTOR]."
```
- The phrase "one by one" (or its equivalent) is doing enormous work — say it
- Countdown language creates completion pressure

**PROCESS**
```
"[DURATION] later, [STATE CHANGE]."
"Every [UNIT] gets [TREATMENT]."
```
- Time compression must be stated, not just shown ("four hours later")

**BUILD**
```
"Now we [ASSEMBLE/REFINE ACTION]."
"[PRECISION CLAIM] — exactly [NUMBER] [UNIT]."
```
- Fastest cuts in the video sit here (~1.6s average)

**REVEAL**
```
"And here's the result."   ← or a beat of silence, which is often stronger
"[BEFORE STATE] → [AFTER STATE]."
```
- Consider **no narration at all** over the reveal — music + SFX only. Silence after 44 seconds of talking is powerful punctuation.
- Explicitly call back the opening declaration to close the loop

---

## Stage 3 — Video ideation

**Goal:** one specific video concept mapped to all six phases before a single image is generated.

### 3.1 The ideation worksheet

Fill this in fully. If any cell is blank, you are not ready to script.

```
VIDEO #:
WORKING TITLE:

SUBJECT (the thing being transformed):
BEFORE STATE (be visceral and specific):
AFTER STATE (be aspirational and specific):
THE ABSURD CONSTRAINT (what makes this irrational):
THE NUMBER (the quantity or precision claim):
PREDICTED TOP COMMENT:

PHASE MAP
  DECLARE  — the declaration sentence:
  ASSESS   — what is measured, with what tool:
  ISOLATE  — what single unit is attacked, how many are there:
  PROCESS  — what bulk treatment happens, over what stated duration:
  BUILD    — what is assembled/refined, to what precision:
  REVEAL   — how the before/after is presented:

LOOP DEVICE (how the last frame rhymes with the first):
NEW ELEMENT (what makes this different from my last video):
```

### 3.2 The variation engine ⚠️

This is your defense against the mass-production flag. **Every video must change at least two of these axes** versus the previous upload:

| Axis | Options |
|---|---|
| Subject | different species / object / material entirely |
| Problem type | dirt vs damage vs disorder vs decay vs miniaturization |
| Tool | new instrument, new machine, new technique |
| Environment | new room, new lighting, new time of day |
| Reveal device | Polaroid, pinboard, split-screen, side-by-side, mirror, display case |
| Emotional register | absurdity vs satisfaction vs tension |
| Structure | swap phase order, merge two phases, add a failure beat |

Keep a running log so you can prove — to YouTube and yourself — that no two uploads are the same.

### 3.3 The failure beat (advanced)

Once you have 3–4 videos out, introduce a **failure beat** in the PROCESS or BUILD phase: something goes wrong and gets corrected. This is the single strongest anti-slop signal, adds tension, and reliably lifts comments ("I panicked at 0:32").

Use the **Ideation Prompt** (Appendix A.5) to generate candidates, then complete the worksheet by hand.

---

## Stage 4 — Scripting

**Goal:** ~120 words that carry 25 scenes.

### 4.1 The word-count math

```
Target runtime × words-per-second = raw budget
52s × 2.4 w/s = 125 words
minus a sparse REVEAL      = 115–125 words actual
```

The reference build allots **115–125 words across 52 seconds**. That is below 52 × 2.4 = 125 because REVEAL is deliberately sparse — 8–12 words, or none at all. Write to the number. Long scripts are the #1 cause of a video running past 59s and losing its Shorts slot.

### 4.2 Script rules

1. **First word must be content.** Not "so", not "okay", not "today on…". The very first syllable should carry information.
2. **One idea per scene.** If a sentence needs two shots, split it into two sentences.
3. **Numbers everywhere.** Numbers are the texture of this format. "A lot of tangles" → "4,000 tangles".
4. **Present tense, active voice.** "We trim the fur" not "the fur is being trimmed".
5. **No filler adjectives.** "Beautiful", "amazing", "incredible" are dead weight. Show it instead.
6. **Never explain the joke.** Don't say "which is completely unnecessary". The absurdity must be delivered deadpan.
7. **Sentence length varies.** Long, long, short. The short one lands.
8. **Read it aloud with a timer.** Out loud. Every time. Adjust until it hits the target within 2 seconds.

### 4.3 The AI-drafting workflow

1. Feed the model your teardown formula + your ideation worksheet (**Scripting Prompt**, Appendix A.6)
2. Get a draft
3. ⚠️ **Rewrite it heavily.** The model has never run a channel. Expect to change 40–60% of it.

**What AI reliably gets wrong, and what to do:**

| AI failure | Fix |
|---|---|
| Opens with a greeting or throat-clearing | Delete the first sentence. Almost always. |
| Explains the absurdity | Cut every self-aware aside |
| Vague quantities ("many", "several") | Replace with a hard number |
| Uniform sentence length | Break rhythm manually |
| Adjective stacking | One adjective per noun, maximum |
| Too many words for the runtime | Cut 25% and re-time |
| Weak final line | Write the last line yourself, always |
| Generic transitions ("next up", "moving on") | Replace with a concrete action |

### 4.4 Script deliverable format

```
[00.0–02.6] DECLARE  | "Today we remove every one of the 4,000 tangles in this dog's coat."
[02.6–05.0] DECLARE  | "By hand."
[05.0–07.2] ASSESS   | "First, we measure the damage."
...
```

Timecoded, phase-tagged, one line per scene. This document becomes the spine of your shot list and your edit.

---

## Stage 5 — Shot list / storyboard

**Goal:** an unambiguous list of every image you need to generate, before you open Higgsfield.

⚠️ Generating without a shot list is how people burn 300 credits and end up with 40 unusable images.

### 5.1 The shot list table

| # | Phase | In–Out | Dur | Shot type | Subject & action | Camera move | Reference plates used | Image prompt ID | Motion prompt ID | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 | DECLARE | 0.0–2.6 | 2.6 | MCU | Gloved hands hold Polaroid "BEFORE" toward lens | slow push-in | ENV-01 | IMG-01 | MOT-01 | ☐ |
| 02 | DECLARE | 2.6–5.0 | 2.4 | WIDE | Subject sitting centre of room, lit from window | static | ENV-01, SUB-01 | IMG-02 | MOT-02 | ☐ |

### 5.2 Shot-type vocabulary (use these, don't improvise)

| Code | Name | Use it for |
|---|---|---|
| **XCU** | Extreme close-up | ISOLATE phase — the single unit, texture, detail |
| **CU** | Close-up | Reactions, tools contacting subject |
| **MCU** | Medium close-up | Hands working, the primary "process" shot |
| **MS** | Medium shot | Subject + immediate context |
| **WIDE** | Wide | Establishing, ASSESS, and the REVEAL |
| **OTS** | Over-the-shoulder | Operator POV, adds "documentary" credibility |
| **TOP** | Top-down / overhead | Layouts, grids, arrangements, counting shots |
| **MACRO** | Macro | The hero texture shot; use sparingly, it's expensive attention |

### 5.3 Coverage rules

- **Vary shot size on consecutive cuts.** Two WIDEs in a row reads as a mistake. WIDE → XCU → MCU is the natural rhythm.
- **Every phase gets at least one XCU or MACRO.** Detail is what sells "handmade".
- **One overhead per video minimum** — TOP shots are inherently satisfying and highly shareable.
- **Reserve your best-looking generation for scenes 1–3.** Retention is decided in the first 3 seconds; spend disproportionate effort there.
- **Plan 25% more shots than you need.** Some generations will fail. Overshoot.

Use the **Shot List Prompt** (Appendix A.7) to convert your timecoded script into this table, then edit it by hand.

**Output of Stage 5:** a shot list with 22–28 rows, every row assigned a prompt ID.

---

## Stage 6 — The Visual Bible (consistency system)

**Goal:** every shot in the video looks like it came from the same camera, in the same room, on the same day.

This is the difference between a video that reads as "a film" and one that reads as "a folder of AI images". It is the most under-appreciated stage.

Prompts for this stage: **Plate Generation Prompts** (Appendix A.9).

### 6.1 The plate system

Before generating any scene, generate a small set of **plates** — canonical reference images you will feed back into every subsequent generation.

| Plate | Code | What it is | How many |
|---|---|---|---|
| **Environment plate** | ENV-01 | The empty room/space, no subject present, correct lighting | 1–2 |
| **Subject plate** | SUB-01 | The hero subject, neutral pose, plain background | 1–2 |
| **Operator plate** | OPR-01 | The hands/arms/uniform of whoever is doing the work | 1 |
| **Tool plate** | TOOL-01… | Each significant instrument, on a clean surface | 1 per tool |
| **Style plate** | STY-01 | A pure look/grade reference — no content, just palette and light | 1 |

⚠️ Generate the **environment plate first and with no subject in it.** A clean empty room is far easier to make consistent, and it becomes the anchor for everything else.

### 6.2 The consistency toolkit in Higgsfield

| Feature | What it does | When to use it |
|---|---|---|
| **Reference image** | Feeds an existing image in as a composition/style anchor | Every single scene generation, without exception |
| **Soul ID** | Trains on ~20 photos (~3 min) to lock a character's identity across generations | Recurring on-screen character (a mascot, a recurring pet, a host) |
| **Soul HEX** | Adopts the colour palette from an uploaded image | Locking a consistent grade across the whole video |
| **Soul Moodboard** | Turns a collection of references into a single creative direction | Establishing the look at the start of a series |
| **Nano Banana** | Strong reference-control image model | Fast iterations where you need the reference honored tightly |
| **Popcorn** | Storyboard / multi-frame sequences | Generating several consecutive beats that must match |
| **Seedream** | Handles complex, reasoning-heavy prompts | Elaborate scenes with many specified elements |
| **GPT Image** | Accurate in-image text | Labels, signage, the "BEFORE" Polaroid, packaging |
| **Recraft / FLUX** | Photoreal or vector; speed-optimized | Utility images, plates, quick tests |

### 6.3 The consistency contract

Write this down once per video and paste it into **every** image prompt:

```
CONSISTENCY CONTRACT (paste into every prompt)
- Location: [ONE-SENTENCE DESCRIPTION OF THE SPACE]
- Lighting: [SOURCE + DIRECTION + QUALITY + COLOUR TEMP]
- Camera baseline: [FOCAL LENGTH] lens, [APERTURE] — override per shot; see note below
- Grade: [FILM STOCK / COLOUR PALETTE / CONTRAST]
- Surfaces: [MATERIALS PRESENT IN THE ROOM]
- Do not include: [LIST OF THINGS THAT MUST NEVER APPEAR]
```

Example filled in:
```
- Location: a small, slightly worn grooming salon with tiled walls and a stainless steel table
- Lighting: soft north-facing window light from camera-left, cool daylight ~5600K, gentle falloff
- Camera baseline: 35mm lens, f/2.8, chest height, eye-level with the table
- Grade: muted desaturated palette, slight film grain, lifted blacks, Kodak Portra feel
- Surfaces: white subway tile, brushed steel, pale wood, worn grey rubber matting
- Do not include: text, logos, watermarks, other people, modern smartphones, harsh direct sun
```

⚠️ **The camera line is the one part of the contract you override per shot.** Location, lighting, grade, surfaces and exclusions must be identical in every prompt — that is what creates continuity. Focal length and aperture change with shot type: roughly 24mm f/5.6 for WIDE, 35mm f/2.8 for MS/MCU, 50mm f/4 for CU, 100mm macro f/4 for XCU/MACRO, 50mm f/8 for TOP.

### 6.4 Aspect ratio and resolution

- Generate at **9:16** for everything that will be used full-frame.
- For any shot you might want to reframe or push into, generate at the **highest 9:16 resolution available** and crop *in* during the edit. A slow scale from 100% to 112% on a high-res still is a free, artefact-free camera move. Do not generate at 1:1 or 4:3 hoping to crop to 9:16 — you lose more width than you gain headroom.
- Set aspect ratio **per generation**; it is not a global setting and it varies by model.

---

## Stage 7 — Image generation

**Goal:** 22–28 finished stills that cut together as one piece.

Prompt template for this stage: **Image Generation Prompt Template** (Appendix A.8).

### 7.1 The image prompt anatomy — 7 blocks

Every image prompt should contain these, in this order. Missing blocks are where inconsistency creeps in.

```
1. SHOT TYPE + FRAMING     → "Extreme close-up, vertical 9:16 composition,"
2. SUBJECT + STATE         → "a matted section of a scruffy terrier's fur, heavily tangled and dull,"
3. ACTION / POSE           → "being separated by a fine steel comb held in a gloved hand,"
4. ENVIRONMENT             → "on a stainless steel grooming table in a tiled salon,"
5. LIGHTING                → "soft cool window light from camera-left, gentle shadow falloff,"
6. CAMERA / LENS           → "shot on 100mm macro lens at f/4, shallow depth of field, just above table height,"
7. GRADE + NEGATIVES       → "muted desaturated palette, fine film grain. No text, no logos, no watermark, no extra hands."
```

### 7.2 Prompt-writing rules

| Rule | Why |
|---|---|
| **Describe, never instruct** | "A dog with matted fur" works; "make the dog look dirty" does not |
| **Nouns and materials over adjectives** | "brushed steel", "worn rubber", "damp fur" beats "nice", "cool", "professional" |
| **One subject per image** | Multiple subjects multiply anatomy errors |
| **Specify hand count explicitly** | "two gloved hands" — hands are the #1 failure point |
| **Name a real lens and aperture** | Models are trained on EXIF-tagged photography; this measurably improves realism |
| **Always add negatives** | `No text, no watermark, no logo, no extra limbs, no duplicate objects, no distorted faces` |
| **Don't over-prompt** | Beyond ~120 words the model starts dropping elements. Prune the least important. |

### 7.3 The generation loop

```
For each shot in the shot list:
  1. Load the relevant plates as reference images (ENV + SUB + TOOL)
  2. Paste the consistency contract
  3. Write the 7-block prompt
  4. Generate 4 variations
  5. QA against the checklist (7.4)
  6. If none pass → change ONE variable and regenerate
  7. Save the winner as IMG-[NN] in your project folder
  8. If this shot introduces a new element that recurs → promote it to a plate
```

⚠️ **Change one variable at a time.** If you rewrite the whole prompt after a bad result you learn nothing and burn credits.

**Common single-variable fixes:**

| Problem | Change this one thing |
|---|---|
| Wrong mood | The lighting block only |
| Wrong composition | The shot type + framing block only |
| Subject looks different from other shots | Add/strengthen the subject reference image |
| Too clean / too "AI" | Add wear: "slight scuffs, dust, uneven surfaces, worn edges" |
| Too busy | Delete the environment block's least important noun |
| Text garbage in frame | Add "no text" to negatives, or switch to GPT Image if text is intentional |

### 7.4 Image QA checklist

Before you accept an image, check all of these:

- [ ] **Hands** — correct finger count, natural joints, plausible grip
- [ ] **Anatomy** — no extra limbs, no fused objects, eyes match
- [ ] **Text** — no garbled lettering anywhere (unless intentional and correct)
- [ ] **Continuity** — same room, same light direction, same palette as adjacent shots
- [ ] **Subject identity** — the subject reads as the *same* subject as the previous shot
- [ ] **Scale logic** — objects are the right size relative to each other
- [ ] **Reflections and shadows** — consistent direction, present where they should be
- [ ] **9:16 safe area** — nothing critical in the top 15% (where the title sits) or bottom 20% (captions, UI)
- [ ] **Loop check** — for shot 01 and the final shot, do they rhyme visually?

### 7.5 The "put love into shot 1" rule ⚠️

The single highest-ROI action in this entire playbook: **spend 3–5× as long on your first shot as any other.**

The transcript-proven technique: don't just generate the scene — generate a *device*. A Polaroid held up to camera, an object placed on a display stand, a hand pulling back a cloth. A device does three things:

1. Adds a foreground layer, which reads as depth and therefore as "real"
2. Creates a physical prop you can call back in the REVEAL, closing the loop
3. Gives the motion model something concrete to animate

If your first shot is a plain establishing shot, regenerate it as a device shot.

---

## Stage 8 — Animating stills into clips

**Goal:** 22–28 short clips with plausible, restrained motion.

### 8.1 Choosing a video model

| Model | Strength | Use for |
|---|---|---|
| **Seedance** | Realistic motion, especially living subjects and expressions | Any shot with an animal or person |
| **Kling** | Longer clips, multi-shot continuity, cinematic feel | Establishing shots, reveals, anything needing 8–10s |
| **Higgsfield DOP** | Directed camera moves and VFX | Shots where the *camera* is the motion |
| **Wan** | First-frame/last-frame control | Continuing a scene, or a controlled state change |
| **Veo / Sora** | High fidelity, native audio on some configs | Hero shots where budget is justified |
| **Grok Imagine** | Video with synchronized audio | Shots where diegetic sound helps |

Credit cost varies significantly by model, resolution and duration — cheaper models for utility shots, expensive models for shots 1–3 and the reveal.

### 8.2 Motion prompt anatomy — 4 blocks

Full template and per-phase examples: **Motion / Video Prompt Template** (Appendix A.10).

```
1. SUBJECT MOTION   → "the terrier shifts its weight and blinks slowly,"
2. CAMERA MOTION    → "the camera pushes in very slowly,"
3. AMBIENT MOTION   → "dust drifts through the light beam, fur moves slightly in the air,"
4. CONSTRAINTS      → "no cuts, no scene change, no morphing, subject stays in frame, motion is subtle and continuous"
```

### 8.3 Motion rules ⚠️

| Rule | Why |
|---|---|
| **One motion idea per clip** | Asking for subject motion + camera motion + an action almost always produces morphing |
| **Slow beats fast** | Slow push-ins and slow pans hold up; fast moves expose artefacts |
| **Never ask for a cut** | The model will produce a scene change mid-clip and you'll lose the shot |
| **Avoid full-body locomotion** | Walking, running and jumping are where AI video visibly breaks |
| **Favour micro-motion** | Breathing, blinking, steam, water, dust, fabric, hair, light flicker — these sell "real" cheaply |
| **Generate longer than you need** | A 5s generation trimmed to ~2s lets you pick the cleanest window |
| **Hands should already be in contact** | Motion that starts mid-action avoids the model inventing an approach |

### 8.4 Camera moves by phase

| Phase | Preferred camera motion |
|---|---|
| DECLARE | Slow push-in, or static with a subtle foreground move |
| ASSESS | Static, or slow tilt down the subject |
| ISOLATE | Macro static / very slow drift — let the detail be the motion |
| PROCESS | Slow orbit or overhead push; a locked-off time-lapse feel |
| BUILD | Faster whips and snap zooms are acceptable here only |
| REVEAL | Slow pull-back, or a rise from detail to wide |

Higgsfield's camera presets (bullet time, crash zoom, 360 rotation and others) are useful — but for this format, **use at most two "showy" moves per video**. Restraint reads as production value; constant movement reads as a demo reel.

### 8.5 Clip QA checklist

- [ ] No morphing of the subject mid-clip
- [ ] No scene change / no cut inside the clip
- [ ] Hands and tools stay coherent for the full duration
- [ ] Motion is continuous, not looping/stuttering
- [ ] Subject stays in frame
- [ ] There is at least 1s of clean usable footage beyond your intended trim
- [ ] Light direction unchanged from the source still
- [ ] Frame rate and resolution match your project settings

### 8.6 When a clip won't work

Escalation ladder — try in this order:

1. Simplify the motion prompt to a single idea
2. Reduce the requested duration
3. Switch model (Seedance ↔ Kling ↔ Wan)
4. Regenerate the *source image* with a composition that's easier to animate (subject more centred, less occlusion)
5. Accept a static shot and create motion in the edit (slow Ken Burns push on the still — often indistinguishable, and free)

Point 5 is not a failure. **A slow digital push on a beautiful still beats a mediocre AI clip every time.**

---

## Stage 9 — Audio: voiceover, SFX, music

**Goal:** an audio bed that makes AI visuals feel physical.

Audio is where AI video most often gives itself away — not because the sound is bad, but because there *isn't any*. Real footage has texture. Add it.

### 9.1 Voiceover

**In Higgsfield:** the Audio section offers Voiceover (generate a track and lay it over your video), Change Voice, and Translate. You can use preset voices or upload/record an MP3/WAV sample to create a custom voice.

Direction script for the voice: **Voiceover Direction Prompt** (Appendix A.11).

**Voice selection criteria:**

| Attribute | Recommendation |
|---|---|
| Tone | Deadpan, matter-of-fact. The absurdity works because the narrator doesn't acknowledge it. |
| Pace | Slightly faster than conversational, ~2.4 w/s |
| Register | Lower pitch reads as more authoritative and cuts through phone speakers better |
| Consistency | **Pick one voice and never change it.** It's the only continuous element across your channel. |
| Custom voice | Recording your own sample gives you a voice no other channel has — a strong originality signal |

**VO production workflow:**

1. Generate the whole script as **one continuous take** (better prosody than line-by-line)
2. Also generate **individual lines** for any line you'll need to retime
3. Download as WAV where possible
4. In the NLE: strip silence, then manually reinsert deliberate pauses
5. Normalize the **VO stem** to -16 LUFS integrated (the finished master lands at -14 — see 9.5)
6. Light compression (3:1, ~-18dB threshold) so it stays present under music

⚠️ **Cut the dead air first, then sync picture to voice** — not the other way around. The voice is the spine.

### 9.2 Lipsync (only if you have an on-screen speaker)

If a character speaks on camera, Higgsfield's **Lipsync Studio** (under Video) offers image-to-video options (Veo 3, Kling 2.6, Wan 2.5, Kling Avatars 2.0, Higgsfield Speak 2.0, Infinite Talk) and video-to-video options (Kling Lipsync, Sync Lipsync 3).

For this format you usually **don't want an on-screen narrator** — hands-and-process is stronger. But a single talking beat can work as a pattern interrupt in the PROCESS phase.

Some models (Kling 3.0, Seedance 2.0, Wan 2.5) co-generate audio and video together, which aligns sound to physical action better than layering afterwards.

### 9.3 Sound design ⚠️ (the highest-leverage 20 minutes in the edit)

**Rule: every visible physical interaction gets a discrete sound.**

| On screen | Sound to add |
|---|---|
| Tool touches subject | Contact click / scrape |
| Water | Splash, drip, pour, drain |
| Cloth / fur / hair | Rustle, brush stroke |
| Metal instrument | Ting, snip, clink |
| Machine | Motor hum in, motor out |
| A measurement being taken | A single soft "beep" or click |
| The reveal | Riser into a single impact, then let the music breathe |

Aim for **8–15 discrete SFX** in a 50-second video. Free sources: Freesound, Pixabay, YouTube Audio Library, your NLE's built-in library.

**Whooshes on cuts:** add a soft whoosh on roughly 1 in 4 cuts — not every cut, which becomes exhausting.

### 9.4 Music

| Guideline | Detail |
|---|---|
| Genre | Ambient / minimal / rhythmic underscore. Nothing with vocals. |
| Level | -22 to -25 LUFS under VO; duck 4–6 dB under each line |
| Structure | Should build subtly and hit its peak at the REVEAL |
| Rights | Use YouTube Audio Library, Epidemic/Artlist, or a licensed track. **Never** a commercial song — Content ID will remove your monetization |
| Loop | End the track cleanly at the last frame so the video loops without a musical seam |

### 9.5 Final mix targets

```
Integrated loudness:  -14 LUFS (YouTube's normalization target)
True peak:            ≤ -1.0 dBTP
VO:                   -16 LUFS, always the loudest element
SFX:                  -20 to -18 LUFS, peaks around the VO
Music:                -24 LUFS, ducked under VO
```

Check on **phone speakers**, not headphones. That's where it will be watched.

---

## Stage 10 — Edit assembly

**Goal:** turn 25 clips and a VO into a 50-second video with no dead frames.

### 10.1 Project settings

```
Resolution:   1080 × 1920 (9:16)
Frame rate:   30fps (or 24fps for a more filmic feel — be consistent)
Duration:     48–55 seconds, hard cap 59s
Export:       H.264, ~15–20 Mbps, AAC 320kbps
Colour:       Rec.709
```

### 10.2 The assembly order

1. **VO first.** Drop the full voiceover on A1. Strip silence. Set the spine.
2. **Mark phase boundaries** with markers at your six phase timecodes.
3. **Lay picture to voice.** Each clip's in-point should land on the word it illustrates.
4. **Trim to rhythm.** Now go through and tighten every cut. Target ~2.1s average, accelerating through ISOLATE and PROCESS to ~1.6s in BUILD, then releasing in REVEAL.
5. **Sound design pass.** Every interaction gets a sound.
6. **Music pass.** Add, level, duck.
7. **Captions.**
8. **Grade pass** — apply one consistent LUT/adjustment across everything to unify generations from different models. ⚠️ This step alone fixes 80% of "these shots don't match".
9. **Loop check** — play the last 3 seconds into the first 3 seconds. Does it feel continuous?
10. **Phone check** — export, watch on your phone at arm's length, with sound at 50%.

### 10.3 Cut rhythm rules

- **Cut on action**, not between actions. A cut in the middle of a hand movement is invisible; a cut between two static moments is felt.
- **No shot under 1.2s** unless it's part of a deliberate 3-shot burst.
- **No shot over 3.5s** except the final reveal, which may run to 4s.
- **Never hold a shot after the VO line about it has ended** — the moment the sentence ends, cut.
- **One 3-frame hold** somewhere in the BUILD phase (a snap freeze on a moment of precision) reads as intentional craft.

### 10.4 Captions

| Setting | Recommendation |
|---|---|
| Style | Bold sans-serif, white with a hard black stroke or a subtle shadow |
| Size | Large — roughly 8–10% of frame height |
| Position | Vertically centred-low, above the bottom 20% UI safe area |
| Grouping | 2–4 words at a time, not full sentences |
| Timing | Word-level sync where your tool supports it |
| Emphasis | Colour-highlight the **numbers**. Numbers are the hook of this format. |
| Animation | Simple pop-on. No bouncing, no karaoke wipes. |

⚠️ Do not put anything in the **top 15%** (title/channel overlay) or **bottom 20%** (like/comment/description UI) of the frame.

### 10.5 The loop device

The last frame should visually rhyme with the first. Options:

- Open with the "BEFORE" Polaroid → close by placing the "AFTER" Polaroid beside it
- Open on a specific spot on the table → end on the same empty spot
- Open with a wide of the room → end with the same wide, subject transformed
- Open with an object being placed down → end with it being picked up

A tight loop can push average-percentage-viewed above 100%, which is the single strongest signal you can send.

---

## Stage 11 — Thumbnail & first frame

For Shorts the custom thumbnail matters less than for long-form — it affects browse/home-feed placement, not the Shorts feed. But it costs 10 minutes and it makes your channel page look professional, which affects subscribe rate.

**The approach that costs nothing:** design your thumbnail as **the actual first frame of the video file**. Then, when setting a custom thumbnail, you simply select frame one.

Generate it with the **Thumbnail Prompt** (Appendix A.13).

**Thumbnail design rules:**
- One subject, one idea
- Before/after split is the highest-performing layout for transformation content
- 3–5 words maximum, in a heavy font, high contrast
- Test at 20% size — if unreadable, simplify
- Consistent treatment across uploads so your channel page has a visual identity

**Setting a custom thumbnail on a Short:** try YouTube Studio on desktop first — it works for most accounts now. If the option isn't there, use the **YouTube mobile app**: open the Short → ⋮ → Edit → pencil icon → select frame → Save. Because your thumbnail *is* frame one, you simply confirm the default selection.

---

## Stage 12 — Upload & metadata

Generate all of this with the **Title, Description & Tags Prompt** (Appendix A.12).

### 12.1 Title formula

Derive your title pattern from your teardown, then apply it consistently. Common high-performers for this format:

```
"I [VERB]ED [ABSURD QUANTITY] [OBJECT] [EMOJI][EMOJI]"
"[SUBJECT]'s [N]-Hour Transformation [EMOJI][EMOJI]"
"Removing Every [UNIT] From [SUBJECT] [EMOJI][EMOJI]"
```

Rules:
- **Include the number.** Always.
- **Front-load the surprising word** — mobile truncates.
- **Two emojis at the end** — a convention across high-performing Shorts in this format. It's a style choice, not a proven lever; adopt it because it matches the format's visual grammar, and drop it if your own data says otherwise.
- **Under 60 characters.**
- Do not include `#shorts` in the title; it is unnecessary and eats characters.

### 12.2 Description

Keep it short. 2–3 lines describing what happens, then three hashtags.

```
[ONE SENTENCE DESCRIBING THE VIDEO]
[ONE SENTENCE ABOUT THE PROCESS OR RESULT]

#[BROAD TOPIC] #[FORMAT] #[NICHE]
```

Three hashtags is optimal — more dilutes.

### 12.3 Upload settings checklist

- [ ] **Title** — formula applied, number present, 2 emojis
- [ ] **Description** — 2–3 lines + 3 hashtags
- [ ] **Thumbnail** — set (from mobile if needed)
- [ ] **Playlist** — add to a series playlist (helps session watch time)
- [ ] **Audience** — "No, it's not made for kids"
- [ ] **Altered content** — **Yes**, if the video realistically depicts things that didn't happen
- [ ] **Tags** — 8–12 relevant tags; low impact, but free
- [ ] **Language & captions** — set language; upload your caption file if you have one
- [ ] **Category** — most relevant to the topic
- [ ] **Comments** — on, sorted by top. Comments are a ranking signal; never disable them.
- [ ] **Visibility** — Public. Do not schedule your first few; publish when you can monitor.

### 12.4 Publishing cadence ⚠️

**Do not upload a second video while the first is being pushed.**

**Definition of a flatline:** views-per-hour has fallen below roughly 10% of its peak rate *and stayed there for 12+ consecutive hours.* A dip is not a flatline. A quiet overnight window is not a flatline.

The rule: hold the next upload until that condition is met. Uploading during an active push splits the algorithm's attention and can kill both videos.

⚠️ A flatline means "publish the next one" — it does **not** mean "this video is finished". Flatlined videos frequently get pushed again days later. Never delete or re-upload a video because it went quiet.

While waiting, produce the next video. You should always have 1–2 finished videos in reserve.

---

## Stage 13 — Reading the analytics

### 13.1 What the pushes look like

New channels get **test pushes**: YouTube serves the Short to a small audience, measures, then decides whether to widen. Expect a stepped pattern, not a smooth curve:

```
Views
      │                                    ▄████
      │                              ▄▄████████
      │                     ▄▄▄██████
      │          ▄▄▄▄██████
      │  ▄▄█████
      └──┴────┴────┴────┴────┴────┴────┴────┴──── hours
         1    5    7   12   20   27   36   48
        push1 push2 push3  plateau   BIG PUSH
```

**A plateau is not failure.** Videos routinely go quiet for 12+ hours and then get pushed hard. Do not delete, do not re-upload, do not panic-post. Use the flatline rule in 12.4 to decide when to *publish the next video* — never to decide that this one is dead.

### 13.2 The metrics that matter, in order

| Metric | Where | What good looks like | What it means |
|---|---|---|---|
| **Average percentage viewed** | Studio → Content → video → Analytics | **≥80%** on a ~52s Short; **>85%** is strong | The single best predictor of continued pushing |
| **Swipe-away rate / first 3s** | Retention graph, first seconds | <25% drop in first 3s | Your hook is working |
| **Retention graph shape** | Analytics → Engagement | Smooth shallow decay, no cliffs | Cliffs show you exactly which scene to fix |
| **Likes ÷ views** | Analytics | >4% | Emotional resonance |
| **Comments ÷ views** | Analytics | >0.15% | Strong signal; often lags views by 12–24h |
| **Subs from this video** | Analytics → Audience | Any is good early | Format is worth returning for |
| **Views per hour** | Real-time | Trending up | Currently in an active push |

⚠️ **Average percentage viewed is the metric.** If it's climbing over the first 24 hours, YouTube is finding a better-matched audience and will keep pushing. A 6-point rise from day 1 to day 2 is an excellent sign.

### 13.3 The decision tree

```
After 24 hours:

Avg % viewed ≥ 80% ?
├─ YES → Views still climbing?
│         ├─ YES → Do nothing. Do not upload. Keep producing.
│         └─ NO  → Hold 12h flatline, then upload next video.
│                  Make the next video a close sibling of this one.
│
└─ NO  → Avg % viewed 60–79% ?
          ├─ YES → Find the cliff on the retention graph.
          │        Cliff in first 3s   → hook/first shot problem
          │        Cliff at 10–20s     → ASSESS is boring; add a number or a tool
          │        Cliff at 25–35s     → PROCESS drags; cut 3 seconds
          │        Even decay          → format is fine, idea was weak
          │        Fix, then publish the next video once this one
          │        has flatlined (see 12.4 — usually within 24h here).
          │
          └─ NO (<60%) → The idea failed the 3 criteria.
                         Re-run Stage 1.5 honestly before making another.
```

When a video underperforms, run the **Retention Diagnostic Prompt** (Appendix A.14) with your analytics pasted in.

### 13.4 What to log per video

Keep a simple spreadsheet. After 5 videos it will tell you more than any guru.

| Video | Topic | Runtime | Scenes | Avg scene | Hook line | 24h views | 48h views | Avg % viewed | Likes % | Comments | Subs | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

---

## Scaling: batching, series, and a weekly cadence

### The sustainable cadence

| Uploads/week | Suitable for | Risk |
|---|---|---|
| 2–3 | Recommended. Enough data to learn, low mass-production risk. | Low |
| 4–5 | Only once your process is fast AND each video passes the variation test | Medium |
| 7+ | Almost always triggers templating; quality drops visibly | High |

### Batching without templating

Batch the *mechanical* steps, never the *creative* ones:

- ✅ Batch: plate generation, VO recording sessions, sound-design library building, upload metadata prep
- ❌ Never batch: ideation, scripting, shot design, edit decisions

### The series structure

Once you have 5+ videos, group them into series with an internal arc — "Season 1: the ten worst cases", "The impossible requests", "Viewer submissions". Series give viewers a reason to binge (session watch time) and give YouTube proof of editorial intent.

### Reinvestment ladder

| Milestone | Next investment |
|---|---|
| First 100k-view video | Upgrade to a higher credit tier so you stop rationing generations |
| 1,000 subs | Buy proper sound-design and music libraries |
| Monetized | Custom voice, better NLE, colour-grading LUTs |
| Consistent 500k+ | A second channel testing a different niche with the same system |

---

## Troubleshooting reference

| Symptom | Most likely cause | Fix |
|---|---|---|
| Video gets 200 views and dies | Hook failed; watch time too low to trigger a push | Rebuild the first 3 seconds; declaration must contain a number |
| High views, low retention | Thumbnail/title over-promised | Align the declaration with what actually happens |
| Views but no comments | No emotional hook; nothing to react to | Add an absurd precision claim or a failure beat |
| Shots look like different videos | No plate system / no unified grade | Regenerate with reference images; apply one LUT across all |
| Clips morph or warp | Motion prompt asked for too much | One motion idea per clip; shorten duration; switch model |
| Hands are wrong | Under-specified hand count and action | "two gloved hands", start mid-action, or reframe to exclude hands |
| Video feels flat despite good visuals | No sound design | Add 8–15 discrete SFX; this is almost always the answer |
| Video runs over 60s | Script too long | Cut to 120 words and re-time; trim the PROCESS phase first |
| Channel views suddenly collapse | Uploaded during an active push, or too many uploads too fast | Pause 48h; return to 2–3/week |
| Monetization denied | Inauthentic content flag | Increase per-video variation, add human-authored commentary, slow the cadence |
| Credits burning fast | Regenerating without changing one variable | Use cheap models for tests, expensive models only for finals |

---

## Appendix A — Full prompt library

Copy-paste ready. Replace everything in `[BRACKETS]`.

---

### A.1 — Channel name prompt

```
I'm starting a YouTube Shorts channel. Here's the premise:

[2–3 SENTENCES: what the channel is, what happens in each video, the emotion it targets]

Generate 25 channel name candidates. Requirements:
- 2–3 words maximum
- One word should evoke a PLACE or PROCESS (e.g. Salon, Lab, Workshop, Forge, Clinic, Depot, Works)
- Easy to spell and say out loud
- Not a real existing brand
- No numbers, no hyphens, no misspelled words

Group them into: (a) literal and clear, (b) slightly odd/memorable, (c) premium/clean.
For each, note in 5 words what feeling it gives.
```

---

### A.2 — Profile picture image prompt

```
Vertical-safe square composition, 1:1. [DESCRIBE A SINGLE HIGH-CONTRAST CONCEPT — 
e.g. "a single split image: the left half is matted, dirty, grey fur; the right half is 
clean, bright, fluffy white fur; the split is a hard vertical line down the centre"].
Studio lighting, even and soft, no harsh shadows. Extremely high contrast between the two 
halves. Shot on 50mm lens, f/4, flat-on to the subject. Clean, bold, poster-like. 
No text, no logos, no watermarks, no people, no background clutter.
```

---

### A.3 — Teardown analysis prompt

```
You are a short-form video structure analyst. Below is a scene-by-scene teardown of 
[N] high-performing YouTube Shorts from [N] channels. Each row is one cut, with timecode, 
duration, visual description, and the narration line.

[PASTE YOUR TEARDOWN TABLES]

Analyse this data and return:

1. PHASE STRUCTURE — the distinct narrative beats that appear across these videos, 
   in order. Name each phase with a single verb. Only include a phase if it appears 
   in a majority of the videos.

2. TIMING TABLE — for each phase: average duration in seconds, average % of total 
   runtime, average number of scenes, average scene duration.

3. SCRIPT FORMULA — for each phase, the recurring SENTENCE PATTERNS (not the 
   sentences themselves). Express as templates with [BRACKETS].

4. VISUAL GRAMMAR — for each phase, the recurring shot types, camera behaviour, 
   and framing choices.

5. PACING CURVE — how does average scene duration change from start to end?

6. HOOK ANALYSIS — the exact structure of the first 3 seconds in each video. 
   What do they have in common?

7. WHAT I'M NOT SEEING — three structural choices these videos make that a 
   casual viewer would miss.

Base every claim on specific rows in the data. Cite the row numbers. If the sample 
doesn't support a claim, say so rather than generalising.
```

---

### A.4 — Niche brainstorm prompt

```
I'm applying a proven short-form video structure to a new, uncontested topic.

THE STRUCTURE:
[PASTE YOUR PHASE FORMULA FROM A.3]

THE THREE CRITERIA any topic must satisfy:
1. UNIVERSAL RELATABILITY — no niche knowledge required; understandable in 2 seconds 
   by anyone aged 10–80 anywhere in the world.
2. EMOTIONAL HOOK — triggers a specific nameable emotion. Absurdity (irrational effort 
   for a pointless outcome) is strongest, but satisfaction, disgust-to-relief, awe at 
   scale, or tension also work.
3. COMPLETION COMPULSION — a specific, verifiable goal is declared in the first 
   3 seconds that the viewer must watch to the end to see fulfilled.

TOPICS ALREADY SATURATED (do not suggest these or close variants):
[LIST THE INSPIRATION CHANNELS' TOPICS]

Generate 20 candidate premises. For each, give:
- The premise in one sentence: "[PLACE/PROCESS] where [SUBJECT IN BAD STATE] becomes 
  [TRANSFORMED STATE] via [ABSURD METHOD]"
- The opening declaration sentence, verbatim, as it would be narrated
- Scores 1–5 for each of the three criteria
- The predicted top comment
- Why it might fail

Then rank the top 5 and explain your ranking. Be harsh — most ideas should score badly.
```

---

### A.5 — Video ideation prompt

```
CHANNEL PREMISE: [YOUR ONE-SENTENCE PREMISE]

PHASE FORMULA:
[PASTE YOUR PHASE FORMULA WITH TIMINGS]

MY PREVIOUS VIDEOS (so we don't repeat):
1. [TOPIC] — [SUBJECT] — [ABSURD CONSTRAINT] — [TOOL USED] — [REVEAL DEVICE]
2. [...]

Generate 10 new video concepts. Each must differ from every previous video on at 
least TWO of these axes: subject, problem type, tool, environment, reveal device, 
emotional register, structure.

For each concept give:
- SUBJECT:
- BEFORE STATE (visceral, specific):
- AFTER STATE (aspirational, specific):
- THE ABSURD CONSTRAINT (what makes this irrational):
- THE NUMBER (the quantity or precision claim):
- DECLARE — the opening line, verbatim:
- ASSESS — what is measured, with what tool:
- ISOLATE — what single unit is attacked, and how many there are:
- PROCESS — the bulk treatment and its stated duration:
- BUILD — what is assembled/refined, to what precision:
- REVEAL — how the before/after is presented:
- LOOP DEVICE — how the last shot rhymes with the first:
- WHICH TWO AXES this differs on vs my previous videos:
- PREDICTED TOP COMMENT:

Do not suggest anything that requires the viewer to know something specialised.
```

---

### A.6 — Scripting prompt

```
Write the narration for a 52-second vertical YouTube Short.

CONCEPT:
[PASTE YOUR COMPLETED IDEATION WORKSHEET]

PHASE STRUCTURE AND TIMING:
DECLARE  0:00–0:05.4  (5.4s, 2 scenes, 12–14 words)
ASSESS   0:05.4–0:14  (8.6s, 4 scenes, 19–23 words)
ISOLATE  0:14–0:26    (12.0s, 6 scenes, 27–31 words)
PROCESS  0:26–0:36    (10.0s, 5 scenes, 22–26 words)
BUILD    0:36–0:44    (8.0s, 5 scenes, 17–21 words)
REVEAL   0:44–0:52    (8.0s, 3 scenes, 8–12 words — sparse or silent)

SCRIPT FORMULA PER PHASE:
[PASTE THE SENTENCE PATTERNS FROM A.3]

HARD RULES:
- Total: 115–125 words. Count them and state the count.
- The first word must carry information. No greeting, no "today on", no "so".
- Present tense, active voice, first person plural ("we").
- Every phase must contain at least one hard number.
- Deadpan tone. NEVER acknowledge that the process is absurd or excessive.
- No filler adjectives (amazing, incredible, beautiful, perfect).
- One idea per sentence — each sentence must be illustratable by a single shot.
- Vary sentence length deliberately. End phases on short sentences.
- Use the phrase "one by one" (or an equivalent) in the ISOLATE phase.
- The final line must call back to the opening declaration.

OUTPUT FORMAT — one line per scene:
[start–end] PHASE | "narration line"

Then below the script, give me:
- Total word count
- Words per second
- Three alternative DECLARE lines, each stronger than the one you used
```

---

### A.7 — Shot list prompt

```
Convert this timecoded script into a shot list.

SCRIPT:
[PASTE YOUR TIMECODED SCRIPT]

CONSISTENCY CONTRACT:
[PASTE YOUR CONSISTENCY CONTRACT]

For each line of narration, produce one or more shots. Return a table with columns:
# | Phase | In–Out | Duration | Shot type | Subject & action | Camera move | Plates needed

SHOT TYPE VOCABULARY (use only these): XCU, CU, MCU, MS, WIDE, OTS, TOP, MACRO

RULES:
- Never place two shots of the same type consecutively.
- Every phase must contain at least one XCU or MACRO.
- Include at least one TOP (overhead) shot in the video.
- Camera moves must be slow and singular: "slow push in", "slow pull back", 
  "slow tilt down", "static", "slow drift left". Nothing faster except in BUILD.
- Shots must be 1.2–3.5 seconds, except the final reveal which may be up to 4s.
- Shot 1 must be a "device" shot: a physical prop held or placed in the foreground, 
  not a plain establishing wide.
- Total shots: 22–28.

Then list every DISTINCT physical element that appears in more than one shot — 
these become my reference plates.
```

---

### A.8 — Image generation prompt template

```
[SHOT TYPE], vertical 9:16 composition, [FRAMING NOTE].

[SUBJECT], [PHYSICAL STATE AND CONDITION IN CONCRETE MATERIAL TERMS], 
[ACTION OR POSE], [WHAT IS TOUCHING/HOLDING IT — specify exact number of hands].

Set in [ENVIRONMENT: one sentence naming 3 specific materials/surfaces].

Lighting: [SOURCE] from [DIRECTION], [QUALITY: soft/hard], [COLOUR TEMPERATURE], 
[SHADOW BEHAVIOUR].

Shot on [FOCAL LENGTH] lens at [APERTURE], [CAMERA HEIGHT AND ANGLE], 
[DEPTH OF FIELD NOTE].

Colour: [PALETTE], [CONTRAST], [GRAIN/TEXTURE NOTE].

No text, no logos, no watermarks, no extra limbs, no duplicate objects, 
no distorted anatomy, no other people, [SHOT-SPECIFIC EXCLUSIONS].
```

**Worked example (ISOLATE phase, 121 words — right at the ceiling; anything longer starts dropping elements):**
```
Extreme close-up, vertical 9:16 composition, subject fills the frame.

A dense matted knot of grey terrier fur, dull and dusty with visible dirt at the roots, 
being slowly separated by the teeth of a fine polished steel comb held in two blue 
nitrile-gloved hands.

Set on a brushed stainless steel grooming table in a tiled salon with pale wood shelving.

Lighting: soft north-facing window light from camera-left, cool 5600K daylight, 
gentle shadow falloff to the right.

Shot on 100mm macro lens at f/4, slightly above table height, very shallow depth of field 
with the background dissolved.

Colour: muted desaturated palette, lifted blacks, fine 35mm film grain.

No text, no logos, no watermarks, no extra limbs, no duplicate objects, no faces.
```

---

### A.9 — Plate generation prompts

**Environment plate (generate FIRST, with no subject):**
```
Wide establishing shot, vertical 9:16, empty room with no people and no animals present.

[DESCRIBE THE SPACE IN 2 SENTENCES, NAMING 4–5 SPECIFIC MATERIALS AND SURFACES]. 
The space is [LIVED-IN / CLINICAL / WORN], with [SPECIFIC IMPERFECTIONS: scuffs, 
water marks, uneven paint, dust].

Lighting: [SOURCE] from [DIRECTION], [QUALITY], [COLOUR TEMPERATURE].
Shot on 24mm lens at f/5.6, chest height, level horizon, deep depth of field.
Colour: [PALETTE], [CONTRAST], fine film grain.

No people, no animals, no text, no logos, no watermarks, no signage.
```

**Subject plate:**
```
Medium shot, vertical 9:16, [SUBJECT] centred against a plain [COLOUR] backdrop.

[SUBJECT DESCRIPTION IN CONCRETE PHYSICAL DETAIL: size, colour, texture, condition, 
distinguishing features — be specific enough that this subject is identifiable].
Neutral pose, facing camera, full body visible.

Lighting: soft even studio light, minimal shadow, 5600K.
Shot on 50mm lens at f/5.6, subject height, eye level.
Colour: neutral, accurate, fine grain.

No text, no logos, no watermarks, no props, no other subjects.
```

**Tool plate:**
```
Top-down product shot, vertical 9:16, [TOOL] laid flat and centred on 
[SURFACE MATERIAL].

[TOOL DESCRIPTION: material, finish, size, condition, any wear].

Lighting: soft overhead light, subtle directional shadow to lower-right, 5000K.
Shot on 50mm lens at f/8, directly overhead, everything in focus.
Colour: [MATCH YOUR PROJECT PALETTE], fine grain.

No text, no logos, no watermarks, no hands, no other objects.
```

---

### A.10 — Motion / video prompt template

```
SUBJECT MOTION: [ONE simple continuous motion — breathing, blinking, a slow turn, 
                 a hand continuing an action already in progress]
CAMERA MOTION:  [ONE slow move, or "the camera remains completely static"]
AMBIENT MOTION: [dust, steam, water, hair, fabric, light flicker — the free realism]
CONSTRAINTS:    No cuts, no scene changes, no camera shake, no morphing or warping, 
                the subject stays fully in frame, all motion is subtle and continuous, 
                lighting does not change, the number of hands and objects does not change.
```

**Per-phase examples:**

```
DECLARE
SUBJECT: two gloved hands hold the Polaroid steady, with the faintest natural tremor
CAMERA: the camera pushes in very slowly toward the Polaroid
AMBIENT: dust motes drift slowly through the window light behind
CONSTRAINTS: [standard]

ASSESS
SUBJECT: the calipers close slowly by a few millimetres against the surface
CAMERA: static
AMBIENT: a slight shift of light across the metal
CONSTRAINTS: [standard]

ISOLATE
SUBJECT: the comb teeth draw slowly downward through the matted section, fibres separating
CAMERA: static macro
AMBIENT: loose fibres drift free and fall out of frame
CONSTRAINTS: [standard]

PROCESS
SUBJECT: foam slowly expands and slides down the surface
CAMERA: very slow overhead push-in
AMBIENT: steam rises, water beads move
CONSTRAINTS: [standard]

BUILD
SUBJECT: the scissors close once, cleanly, and a few strands fall away
CAMERA: fast snap zoom in, then hold
AMBIENT: cut strands drift downward
CONSTRAINTS: [standard]

REVEAL
SUBJECT: the subject holds still, blinks once, fur moves slightly in the air
CAMERA: slow pull back from detail to full body
AMBIENT: light shifts gently, dust drifts
CONSTRAINTS: [standard]
```

---

### A.11 — Voiceover direction prompt

```
Read the following narration in this style:

TONE: Deadpan and matter-of-fact, like a technician documenting a procedure. 
Absolutely no excitement, no upspeak, no "influencer" energy. The content is absurd; 
the delivery must not acknowledge it.
PACE: Brisk — approximately 2.4 words per second. Slightly faster than conversation.
EMPHASIS: Land firmly on every number and every unit of measurement. These are the 
only words that get emphasis.
PAUSES: A short beat after the opening declaration. A slightly longer beat before 
the final line. No pauses elsewhere.
ENERGY ARC: Flat and steady throughout. Do not build. Do not "sell" the ending.

SCRIPT:
[PASTE SCRIPT]
```

---

### A.12 — Title, description & tags prompt

```
Write metadata for a YouTube Short.

VIDEO CONTENT: [2 SENTENCES DESCRIBING WHAT HAPPENS]
THE NUMBER IN THE VIDEO: [N]
THE SUBJECT: [SUBJECT]
MY TITLE FORMULA (derived from proven videos in this format):
[PASTE YOUR TITLE PATTERN]

Generate:

1. TEN title options. Each must:
   - Follow my formula
   - Contain the number
   - Front-load the most surprising word
   - End with exactly two relevant emojis
   - Be under 60 characters including emojis
   Rank them and explain the top 3.

2. A description: 2–3 short lines describing what happens, then a blank line, 
   then exactly 3 hashtags (one broad topic, one format, one niche).

3. Twelve tags, ordered from most to least specific.

Do not use clickbait phrasing that the video doesn't deliver on. The title must be 
literally accurate.
```

---

### A.13 — Thumbnail prompt

```
Vertical 9:16 thumbnail image, designed to be readable at 20% size.

LEFT HALF: [BEFORE STATE — visceral, dirty, damaged, chaotic]
RIGHT HALF: [AFTER STATE — clean, pristine, ordered]
Hard vertical division down the exact centre of the frame.

Extremely high contrast between the two halves. Both halves lit with the same 
soft even light so the difference is the subject, not the lighting.
Shot on 50mm lens at f/5.6, flat-on, subject centred and filling the frame.
Colour: saturated and punchy, high clarity, no film grain.

Leave the top 15% and bottom 20% of the frame visually simple — text and 
interface elements will sit there.

No text, no logos, no watermarks, no extra limbs.
```

---

### A.14 — Retention diagnostic prompt

```
I published a YouTube Short and it underperformed. Diagnose it.

VIDEO STRUCTURE:
[PASTE YOUR TIMECODED SCRIPT WITH PHASE LABELS]

PERFORMANCE:
- Runtime: [N] seconds
- Views (24h / 48h): [N] / [N]
- Average percentage viewed: [N]%
- Retention graph description: [WHERE ARE THE DROPS? Give timecodes.]
- Likes: [N] ([N]% of views)
- Comments: [N]
- Subscribers gained: [N]

MY THREE CRITERIA (the video should satisfy all):
1. Universal relatability
2. Emotional hook
3. Completion compulsion

Analyse:
1. Which of the three criteria did this video actually fail? Be specific and harsh.
2. For each retention drop, name the exact scene and the likely cause.
3. Rewrite my DECLARE lines — give me 5 stronger versions.
4. What is the single change that would most improve the next video?
5. Is this a video problem or a niche problem? If the niche is the problem, say so.

Do not be encouraging. I want the diagnosis, not reassurance.
```

---

## Appendix B — Templates & checklists

### B.1 — Project folder structure

```
/[CHANNEL]/
  /_bible/
      consistency-contract.md
      phase-formula.md
      title-formula.md
      voice-settings.md
      /plates/
          ENV-01.png  SUB-01.png  OPR-01.png  TOOL-01.png  STY-01.png
  /_teardowns/
      channel-a-video-1.md   channel-a-video-2.md   ...
  /_log/
      performance-log.csv
      variation-log.md
  /video-001-[slug]/
      01-ideation.md
      02-script.md
      03-shotlist.md
      /images/     IMG-01.png … IMG-26.png
      /clips/      CLIP-01.mp4 … CLIP-26.mp4
      /audio/      vo-full.wav  vo-lines/  sfx/  music/
      /project/    [NLE project file]
      /export/     video-001-final.mp4
      thumbnail.png
      metadata.md
  /video-002-[slug]/
```

### B.2 — Pre-generation checklist

Before you spend a single credit:

- [ ] Teardown of 9 videos complete (3 channels × 3 videos)
- [ ] Phase formula extracted and written down
- [ ] Topic passes all three criteria at 4+/5
- [ ] Ideation worksheet fully filled in — no blank cells
- [ ] Script written, read aloud, timed to within 2s of target
- [ ] Word count between 115 and 125
- [ ] Shot list complete, 22–28 rows, every row has a shot type
- [ ] Consistency contract written
- [ ] Environment plate generated and approved
- [ ] Subject plate generated and approved
- [ ] Variation check: this video differs from the last on 2+ axes

### B.3 — Pre-upload checklist

- [ ] Runtime under 59 seconds
- [ ] 1080×1920, correct frame rate
- [ ] First 3 seconds are the strongest in the video
- [ ] Every cut lands on action
- [ ] No shot under 1.2s or over 3.5s (final reveal may run to 4s)
- [ ] Unified colour grade applied across all clips
- [ ] 8+ discrete sound effects placed
- [ ] Music present, ducked, ends cleanly
- [ ] Mix at ~-14 LUFS integrated, true peak ≤ -1 dBTP
- [ ] Captions present, numbers highlighted, inside safe areas
- [ ] Last frame rhymes with the first — loop verified
- [ ] Watched end-to-end on a phone, at 50% volume, at arm's length
- [ ] Thumbnail set as frame 1
- [ ] Title has the number and two emojis, under 60 chars
- [ ] Description: 2–3 lines + 3 hashtags
- [ ] "Not made for kids" selected
- [ ] Altered/synthetic content disclosure answered honestly
- [ ] Comments enabled
- [ ] Previous video has flatlined for 12+ hours

### B.4 — The one-page summary

```
1.  Find 3 fast-growing channels in a proven format.
2.  Tear down 9 of their videos, scene by scene, with timecodes.
3.  Extract the PHASE FORMULA — not the topic, the structure.
4.  Pick a topic that passes: relatable + emotional + completion-compulsive.
5.  Map every video to 6 phases: DECLARE, ASSESS, ISOLATE, PROCESS, BUILD, REVEAL.
6.  Write 115–125 words for 52 seconds. Read it aloud with a timer. Cut until it fits.
7.  Build a shot list of 22–28 shots before generating anything.
8.  Generate PLATES first: environment, subject, operator, tools, style.
9.  Every image prompt = 7 blocks + the consistency contract + the plates.
10. Spend 3–5× as long on shot 1 as any other shot. Make it a device shot.
11. Animate with ONE motion idea per clip. Slow beats fast. Static beats broken.
12. Cut to the voice. Then add 8–15 discrete sound effects. Then grade everything once.
13. Make the last frame rhyme with the first.
14. Upload with the number in the title, two emojis, three hashtags, honest disclosure.
15. Watch average percentage viewed. Above 80% means keep quiet and keep producing.
16. Do not upload again until the last video has flatlined for 12 hours.
17. Change two variation axes every single video. That is what keeps you monetizable.
```

---

## Sources

- **YouTube Help — Inauthentic content policies** (the primary source; read it directly before relying on any summary): `https://support.google.com/youtube/answer/16354902`
- **YouTube Help — Disclosing altered or synthetic content**: `https://support.google.com/youtube/answer/14328491`
- [YouTube Inauthentic Content Policy 2026: Monetization Rules](https://www.auditsocials.com/blog/youtube-inauthentic-content-policy-2026-mass-produced-ai-generated-monetization-creators-brands) — third-party summary
- [Higgsfield — How to Use Lipsync, Voiceover, and Aspect Ratios](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-lipsync-voiceover-and-aspect-ratios)
- [Higgsfield — Which AI Model Should You Use](https://higgsfield.ai/creator-hub/help-center/ai-models/which-ai-model-should-i-use)
- [Higgsfield Soul 2.0 — Model Features](https://higgsfield.ai/soul-intro)
- [Higgsfield AI Review 2026 — Features, Pricing](https://fluxnote.io/guides/higgsfield-ai-review)
- Project doc: *how to make ai youtube videos youtube transcript* (the 24-hour channel case study this system is derived from)
