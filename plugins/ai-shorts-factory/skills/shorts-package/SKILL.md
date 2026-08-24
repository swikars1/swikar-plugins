---
name: shorts-package
description: >
  This skill should be used when the user needs upload metadata for a finished short —
  "write the title and description", "package it for upload", "make the thumbnail",
  "what should I tag this", "/shorts-package". It produces ranked title options, a
  description, tags, a thumbnail set as the video's first frame, and the exact answers
  for YouTube's kids and synthetic-content questions. Use as stage 8 of make-short or
  standalone. It stops short of publishing.
metadata:
  version: "0.1.0"
---

# shorts-package — everything except pressing publish

Prepare the upload. This skill does not post to YouTube and must not try to — publishing
stays with the user.

## Step 1 — Titles

Ten options, ranked, with a one-line justification for the top three.

Rules:
- **Include the number.** Always. It is the hook of the format.
- Front-load the surprising word — mobile truncates.
- Two emoji at the end. This is a convention of the format rather than a proven lever;
  drop it if the user's own data disagrees.
- Under 60 characters including emoji.
- Literally accurate. A title the video does not deliver on kills retention, which is the
  only metric that matters here.
- No `#shorts` in the title — unnecessary and it eats characters.

If earlier videos exist in sibling project folders, read their titles and keep the pattern
consistent while varying the specifics.

## Step 2 — Description

Two or three short lines describing what happens, a blank line, then exactly three
hashtags: one broad topic, one format, one niche. More than three dilutes.

## Step 3 — Tags

Eight to twelve, ordered most to least specific. Low impact but free.

## Step 4 — Thumbnail

YouTube gives you two routes, and they are mutually exclusive. **Pick one and say which.**

**Route A — a custom image (default).** Generate a standalone thumbnail through Higgsfield
using the before/after split layout: before state left, after state right, hard vertical
division, extreme contrast between the halves, both lit identically so the difference is
the subject and not the lighting. Three to five words maximum in a heavy font. Keep the
top 15% and bottom 20% visually simple. Save to `<dir>/export/thumbnail.png` and record it
at `package.thumbnail`.

This is the default because shot 1 of the video is required to be a *device shot*, which is
the right opening frame but the wrong thumbnail — it deliberately withholds the payoff.

**Route B — a frame from the video.** No generation needed: pick the strongest frame,
almost always from the REVEAL, and note its timecode for the user. Extract it with
`ffmpeg -ss <t> -i <video> -frames:v 1 export/thumbnail.png`. Cheaper, always perfectly
on-brand, but weaker than a purpose-built split.

Test whichever you choose at 20% size. If it is unreadable there, simplify it rather than
shrinking the text.

Note for the user: try setting the custom thumbnail in YouTube Studio on desktop first; if
the option is not there, the mobile app path is Short → ⋮ → Edit → pencil → Save.

## Step 5 — The upload answers

Write these out explicitly so the user just copies them across:

- **Made for kids:** No — unless the content genuinely is. Content landing in YouTube Kids
  loses comments, personalised ads and most revenue.
- **Altered or synthetic content:** **Yes**, if the video realistically depicts people,
  places or events that did not happen. Photoreal AI footage of a real-looking scene
  qualifies. Disclose it — disclosure and monetization are separate obligations and a
  disclosed video can be fully monetizable, while an undisclosed one risks the channel.
- **Comments:** on, sorted by top. Comments are a ranking signal; never disable them.
- **Playlist:** add to the series playlist.
- **Visibility:** public, published when the user can watch the first hours.

## Step 6 — The cadence check

Look at the sibling project folders. If a previous video was published recently, remind
the user of the rule: hold this upload until the last one has flatlined — views-per-hour
below roughly 10% of peak, held for 12+ consecutive hours. Uploading into an active push
splits the algorithm's attention and can damage both videos.

Also state which two variation axes this video differs on from the last one. If you cannot
name two, say so — that is the signal that the channel is drifting toward templating.

## Step 7 — Write it out

Write `package` into `project.json` and also produce `<dir>/export/metadata.md` containing
the chosen title, the description, the tags, and the upload answers, so the user can work
straight from one file. Then `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/project.py set <dir> --stage package`.

## Output to the user

Deliver `metadata.md` and the thumbnail with `SendUserFile`. Show the top three titles
inline. Close by stating plainly that the pipeline stops here and the upload is theirs.
