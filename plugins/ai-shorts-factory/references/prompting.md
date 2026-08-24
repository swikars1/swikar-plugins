# Prompting for consistency

## The consistency contract

Written once per video, pasted into **every** image prompt.

```
- Location:  [one sentence describing the space]
- Lighting:  [source + direction + quality + colour temperature]
- Grade:     [film stock / palette / contrast / grain]
- Surfaces:  [3-5 materials present in the room]
- Camera baseline: [focal length] lens, [aperture]
- Do not include: [things that must never appear]
```

Worked example:

```
- Location: a small, slightly worn grooming salon with tiled walls and a stainless steel table
- Lighting: soft north-facing window light from camera-left, cool daylight ~5600K, gentle falloff
- Grade: muted desaturated palette, slight film grain, lifted blacks, Kodak Portra feel
- Surfaces: white subway tile, brushed steel, pale wood, worn grey rubber matting
- Camera baseline: 35mm lens, f/2.8, chest height
- Do not include: text, logos, watermarks, other people, modern smartphones, harsh direct sun
```

**The camera line is the only part you override per shot.** Location, lighting, grade,
surfaces and exclusions stay byte-identical across all twenty-five prompts — that identity
is what creates continuity. Focal length and aperture follow the shot type:

| Shot type | Lens |
|---|---|
| WIDE | 24mm f/5.6 |
| MS / MCU | 35mm f/2.8 |
| CU | 50mm f/4 |
| XCU / MACRO | 100mm macro f/4 |
| TOP | 50mm f/8 |

## Shot vocabulary

Use only these codes.

| Code | Name | Use for |
|---|---|---|
| XCU | extreme close-up | ISOLATE — the single unit, texture, detail |
| CU | close-up | reactions, tools contacting the subject |
| MCU | medium close-up | hands working — the primary process shot |
| MS | medium shot | subject plus immediate context |
| WIDE | wide | establishing, ASSESS, REVEAL |
| OTS | over-the-shoulder | operator POV, adds documentary credibility |
| TOP | top-down | layouts, grids, arrangements, counting shots |
| MACRO | macro | the hero texture shot — use sparingly |

## Image prompt anatomy — seven blocks

```
1. SHOT TYPE + FRAMING   "Extreme close-up, vertical 9:16 composition,"
2. SUBJECT + STATE       "a matted section of a terrier's fur, tangled and dull,"
3. ACTION / POSE         "being separated by a fine steel comb held in two gloved hands,"
4. ENVIRONMENT           "on a stainless steel grooming table in a tiled salon,"
5. LIGHTING              "soft cool window light from camera-left, gentle shadow falloff,"
6. CAMERA / LENS         "shot on 100mm macro lens at f/4, shallow depth of field,"
7. GRADE + NEGATIVES     "muted desaturated palette, fine film grain. No text, no logos,
                          no watermark, no extra hands."
```

### Rules

| Rule | Why |
|---|---|
| Describe, never instruct | "a dog with matted fur" works; "make the dog look dirty" does not |
| Nouns and materials over adjectives | "brushed steel", "damp fur" beats "nice", "professional" |
| One subject per image | multiple subjects multiply anatomy errors |
| Specify hand count explicitly | "two gloved hands" — hands are the number one failure point |
| Name a real lens and aperture | models are trained on EXIF-tagged photography; this measurably helps |
| Always add negatives | `no text, no watermark, no logo, no extra limbs, no duplicate objects` |
| Stay under ~120 words | past that the model starts silently dropping elements |

### Single-variable debugging

Change **one** thing per retry. Rewriting the whole prompt after a bad result teaches you
nothing and costs credits.

| Problem | Change only |
|---|---|
| Wrong mood | the lighting block |
| Wrong composition | the shot type + framing block |
| Subject drifts between shots | strengthen the subject reference image |
| Too clean, too "AI" | add wear: scuffs, dust, uneven surfaces, worn edges |
| Too busy | delete the least important noun in the environment block |
| Garbled text | add "no text" to negatives, or switch to a text-accurate model |

## Plate prompts

**Environment plate — generate first, with no subject:**
```
Wide establishing shot, vertical 9:16, empty room with no people and no animals present.
[SPACE IN 2 SENTENCES, NAMING 4-5 SPECIFIC MATERIALS]. The space is [WORN/CLINICAL],
with [SPECIFIC IMPERFECTIONS: scuffs, water marks, uneven paint, dust].
Lighting: [SOURCE] from [DIRECTION], [QUALITY], [COLOUR TEMP].
Shot on 24mm lens at f/5.6, chest height, level horizon, deep depth of field.
Colour: [PALETTE], [CONTRAST], fine film grain.
No people, no animals, no text, no logos, no watermarks, no signage.
```

**Subject plate:**
```
Medium shot, vertical 9:16, [SUBJECT] centred against a plain [COLOUR] backdrop.
[CONCRETE PHYSICAL DETAIL: size, colour, texture, condition, distinguishing features —
specific enough that this subject is identifiable]. Neutral pose, facing camera, full body.
Lighting: soft even studio light, minimal shadow, 5600K.
Shot on 50mm lens at f/5.6, subject height, eye level.
No text, no logos, no watermarks, no props, no other subjects.
```

**Tool plate:**
```
Top-down product shot, vertical 9:16, [TOOL] laid flat and centred on [SURFACE MATERIAL].
[MATERIAL, FINISH, SIZE, CONDITION, WEAR].
Lighting: soft overhead light, subtle shadow to lower-right, 5000K.
Shot on 50mm lens at f/8, directly overhead, everything in focus.
No text, no logos, no watermarks, no hands, no other objects.
```

## Motion prompt anatomy — four blocks

```
SUBJECT MOTION:  one simple continuous motion — breathing, blinking, a slow turn,
                 a hand continuing an action already in progress
CAMERA MOTION:   one slow move, or "the camera remains completely static"
AMBIENT MOTION:  dust, steam, water, hair, fabric, light flicker — the free realism
CONSTRAINTS:     no cuts, no scene changes, no camera shake, no morphing or warping,
                 the subject stays fully in frame, all motion is subtle and continuous,
                 lighting does not change, hand and object count does not change
```

### Per-phase examples

```
DECLARE   two gloved hands hold the Polaroid steady with the faintest natural tremor;
          camera pushes in very slowly; dust drifts through the window light behind.

ASSESS    the calipers close slowly by a few millimetres against the surface;
          camera static; a slight shift of light across the metal.

ISOLATE   the comb teeth draw slowly downward through the matted section, fibres
          separating; camera static macro; loose fibres drift free and fall out of frame.

PROCESS   foam slowly expands and slides down the surface; very slow overhead push-in;
          steam rises, water beads move.

BUILD     the scissors close once, cleanly, and a few strands fall away; fast snap zoom
          in, then hold; cut strands drift downward.

REVEAL    the subject holds still, blinks once, fur moves slightly in the air; camera
          pulls back slowly from detail to full body; light shifts gently, dust drifts.
```

### Rules

- **One motion idea per clip.** Subject *and* camera *and* an action produces morphing.
- **Slow beats fast.** Slow moves hold up; fast moves expose artefacts.
- **Never ask for a cut.** The model will produce a scene change and the shot is lost.
- **Avoid locomotion.** Walking, running and jumping are where AI video visibly breaks.
- **Favour micro-motion.** Breathing, steam, water, dust, fabric, light. Cheap and reliable.
- **Generate longer than you need.** Ask for ~5s for a 2s shot; pick the cleanest window
  with `trim_start`.
- **Start mid-action** so the model does not have to invent an approach.

### When a clip will not work

1. Simplify to a single motion idea
2. Shorten the requested duration
3. Switch model
4. Regenerate the source image with an easier composition
5. **Accept the still** — leave `clip_file` null and let the assembler apply a slow push.

Step 5 is not a failure. A slow push on a beautiful still beats a mediocre AI clip, and it
is free.
