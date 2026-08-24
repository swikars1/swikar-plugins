# The six-phase formula and the 52-second reference build

## Phases

| # | Phase | Job | Viewer's internal state |
|---|---|---|---|
| 1 | DECLARE | State the goal, specifically and absurdly | "Wait, what?" |
| 2 | ASSESS | Measure the subject — establish the problem quantitatively | "Oh, it's that bad" |
| 3 | ISOLATE | Attack one unit of the problem in extreme detail | "One by one?" |
| 4 | PROCESS | Time-lapse or montage of the bulk work | "This took forever" |
| 5 | BUILD | Reassembly and refinement, fast | "It's coming together" |
| 6 | REVEAL | The result, compared against the opening state | "Worth it." |

## The reference build

Every number in this plugin derives from this table. Change it if you like, but change it
consistently — word budget, scene count and shot list all follow from here.

| Phase | Window | Duration | % | Scenes | Avg scene | Words |
|---|---|---|---|---|---|---|
| DECLARE | 0:00–0:05.4 | 5.4s | 10% | 2 | 2.7s | 12–14 |
| ASSESS | 0:05.4–0:14 | 8.6s | 17% | 4 | 2.2s | 19–23 |
| ISOLATE | 0:14–0:26 | 12.0s | 23% | 6 | 2.0s | 27–31 |
| PROCESS | 0:26–0:36 | 10.0s | 19% | 5 | 2.0s | 22–26 |
| BUILD | 0:36–0:44 | 8.0s | 15% | 5 | 1.6s | 17–21 |
| REVEAL | 0:44–0:52 | 8.0s | 16% | 3 | 2.7s | 8–12 |
| **Total** | | **52s** | 100% | **25** | **2.1s** | **115–125** |

- **The 115–125 word total is the constraint.** The per-phase word ranges are guides for
  distribution; they can sum outside the total, and when they conflict the total wins.
- Hard cap 59s. At 60s the Shorts placement is lost.
- Cut rhythm accelerates then releases: ~2.7s → ~2.0s → ~1.6s in BUILD → ~2.7s in REVEAL.
  The final shot may run to 4s.
- ~2.4 words/second across the speaking sections. REVEAL is deliberately sparse or silent.

## What the structure is engineering

1. **A near-vertical hold through 0–5s.** No dead air, no logo, no greeting. The
   declaration is the first sound in the video.
2. **Shallow monotonic decay.** Every cut is a micro-reset of attention. That is why the
   ~2s average matters more than any individual shot.
3. **A loop.** The final frame rhymes with the first, so the video loops seamlessly and
   re-watches push average-percentage-viewed above 100%.

## Script formulas per phase

Patterns, not sentences.

**DECLARE**
```
"Today we [VERB] [ABSURDLY SPECIFIC QUANTITY/PRECISION] [OBJECT]."
"[STAKES OR CONSTRAINT]."
```
Must contain a number or precision claim. Present tense, first person plural. No greeting.

**ASSESS**
```
"First, [MEASUREMENT ACTION]."
"[SUBJECT] measures [NUMBER] [UNIT]."
"That's [COMPARISON THAT MAKES THE NUMBER FEEL BIG]."
```
At least one hard number. Introduce a named tool — tools signal rigour and are visually specific.

**ISOLATE**
```
"Each [UNIT] is [ACTION]ed one by one."
"[NUMBER] to go."
"This one is [PROBLEM DESCRIPTOR]."
```
"One by one" is doing enormous work. Say it. Countdown language creates completion pressure.

**PROCESS**
```
"[DURATION] later, [STATE CHANGE]."
"Every [UNIT] gets [TREATMENT]."
```
Time compression must be stated, not only shown.

**BUILD**
```
"Now we [ASSEMBLE/REFINE ACTION]."
"[PRECISION CLAIM] — exactly [NUMBER] [UNIT]."
```

**REVEAL**
```
"[BEFORE STATE] → [AFTER STATE]."
```
Consider no narration at all. Silence after 44 seconds of talking is powerful punctuation.
Call back the opening declaration to close the loop.

## Camera behaviour per phase

| Phase | Camera |
|---|---|
| DECLARE | slow push-in, or static with a subtle foreground move |
| ASSESS | static, or slow tilt down the subject |
| ISOLATE | macro static / very slow drift — let the detail be the motion |
| PROCESS | slow orbit or overhead push; locked-off time-lapse feel |
| BUILD | faster whips and snap zooms are acceptable **here only** |
| REVEAL | slow pull-back, or a rise from detail to wide |

At most two showy camera moves in the whole video. Restraint reads as production value;
constant movement reads as a demo reel.
