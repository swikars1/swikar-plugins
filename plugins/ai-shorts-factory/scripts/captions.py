#!/usr/bin/env python3
"""
captions.py - build a burned-in caption file (ASS) from the project script.

Splits each script line into 2-4 word chunks, distributes them evenly across the
line's timecode, and highlights numbers in the accent colour (numbers are the hook
of this format, so they get their own colour).

Usage:
  captions.py <project-dir> [--out FILE] [--chunk 3] [--accent FFD400] [--no-highlight]
"""
import argparse, json, os, re, sys

# Only tokens that actually contain a digit count as numbers by default. Spelled-out
# numbers are opt-in via --spelled-numbers, because this format mandates the phrase
# "one by one" and highlighting "one" twice per line looks broken.
NUMBERISH = re.compile(r"^[\$£€]?\d[\d,\.]*(?:st|nd|rd|th|s|mm|cm|m|km|kg|g|%|x)?[.,!?]?$", re.I)
WORDNUM = {"hundred", "thousand", "million", "billion"}


def ass_colour(hexrgb, alpha="00"):
    h = hexrgb.lstrip("#")
    if len(h) != 6:
        raise SystemExit(f"colour must be RRGGBB, got {hexrgb}")
    return f"&H{alpha}{h[4:6]}{h[2:4]}{h[0:2]}"


def ts(t):
    t = max(0.0, float(t))
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:d}:{m:02d}:{s:05.2f}"


def chunk_words(words, n):
    out, i = [], 0
    while i < len(words):
        out.append(words[i:i + n]); i += n
    # avoid a lonely trailing word
    if len(out) > 1 and len(out[-1]) == 1:
        tail = out.pop()
        out[-1] = out[-1] + tail
    return out


def is_number(w, spelled=False):
    bare = w.strip(".,!?\"'").lower()
    if NUMBERISH.match(bare):
        return True
    return spelled and bare in WORDNUM


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--out")
    ap.add_argument("--chunk", type=int, default=3, help="words per caption card (2-4)")
    ap.add_argument("--accent", default="FFD400", help="RRGGBB for numbers")
    ap.add_argument("--font", default="DejaVu Sans")
    ap.add_argument("--no-highlight", action="store_true")
    ap.add_argument("--spelled-numbers", action="store_true",
                    help="also highlight 'thousand', 'million' etc (off by default)")
    ap.add_argument("--size", type=float, default=0.085,
                    help="caption height as a fraction of frame height (default 0.085)")
    a = ap.parse_args()

    pdir = os.path.abspath(a.dir)
    with open(os.path.join(pdir, "project.json")) as f:
        proj = json.load(f)

    script = proj.get("script") or {}
    lines = script.get("lines") or []
    if not lines:
        raise SystemExit("no script.lines in project.json — run shorts-script first")

    spec = proj.get("spec", {})
    W = spec.get("width", 1080); H = spec.get("height", 1920)
    # Keep captions clear of the top 15% title zone and bottom 20% UI zone.
    margin_v = int(H * 0.22)
    margin_h = int(W * 0.07)
    fontsize = int(H * a.size)

    white = ass_colour("FFFFFF")
    accent = ass_colour(a.accent)
    black = ass_colour("000000")

    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{a.font},{fontsize},{white},{white},{black},{black},-1,0,0,0,100,100,0,0,1,{max(3,fontsize//10)},2,2,{margin_h},{margin_h},{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    # Clamp any overlap: two Dialogue events at the same position render on top of
    # each other, which looks like a rendering bug rather than a timing bug.
    usable = []
    for ln in lines:
        text = (ln.get("text") or "").strip()
        if not text:
            continue
        start = float(ln.get("in", ln.get("start", 0)) or 0)
        end = float(ln.get("out", ln.get("end", start)) or start)
        usable.append([start, end, text])
    usable.sort(key=lambda x: x[0])
    for i in range(len(usable) - 1):
        if usable[i][1] > usable[i + 1][0]:
            usable[i][1] = usable[i + 1][0]

    events, cards, clamped = [], 0, 0
    for start, end, text in usable:
        if end <= start:
            clamped += 1
            continue
        words = text.split()
        groups = chunk_words(words, max(2, min(4, a.chunk)))
        span = (end - start) / len(groups)
        for gi, g in enumerate(groups):
            gs = start + gi * span
            ge = gs + span
            parts = []
            for w in g:
                if not a.no_highlight and is_number(w, a.spelled_numbers):
                    parts.append(r"{\c" + accent + "}" + w + r"{\c" + white + "}")
                else:
                    parts.append(w)
            body = r"{\fad(70,70)}" + " ".join(parts)
            events.append(f"Dialogue: 0,{ts(gs)},{ts(ge)},Cap,,0,0,0,,{body}")
            cards += 1

    out = a.out or os.path.join(pdir, "captions", "captions.ass")
    outdir = os.path.dirname(os.path.abspath(out))
    os.makedirs(outdir, exist_ok=True)
    with open(out, "w") as f:
        f.write(head + "\n".join(events) + "\n")

    if not isinstance(proj.get("assembly"), dict):
        proj["assembly"] = {}
    proj["assembly"]["caption_file"] = os.path.relpath(out, pdir)
    with open(os.path.join(pdir, "project.json"), "w") as f:
        json.dump(proj, f, indent=2, ensure_ascii=False)

    result = {"ok": True, "file": out, "cards": cards, "lines": len(lines),
              "font_height_pct": round(a.size * 100, 1)}
    if clamped:
        result["dropped_overlapping_lines"] = clamped
    if not (proj.get("assembly") or {}).get("retimed_to_vo"):
        result["warning"] = ("script timings have not been retimed to the actual voiceover — "
                             "run retime.py first or these captions will drift")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
