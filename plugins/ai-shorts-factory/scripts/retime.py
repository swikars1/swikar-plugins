#!/usr/bin/env python3
"""
retime.py - reconcile the picture timeline with the ACTUAL voiceover.

The script is written to a target runtime, but a TTS read never lands exactly on the
scripted timecodes. Left alone, that offset desyncs the burned captions and every sound
effect, and can truncate the narration. This script measures the real voiceover and
rescales the shots, the script line timings and the SFX marks so all three share one clock.

Run it after shorts-audio and before shorts-assemble.

  retime.py <project-dir> [--max-stretch 0.18] [--tail 0.4] [--dry-run]

--tail leaves a small pad of picture after the last word so the video does not cut on the
final syllable. --max-stretch refuses to proceed if the mismatch is so large that scaling
would visibly wreck the cut rhythm; re-record or re-cut the script instead.
"""
import argparse, json, os, subprocess, sys


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"ffprobe could not read {path}")
    return float(r.stdout.strip())


def rel(pdir, p):
    return None if not p else (p if os.path.isabs(p) else os.path.join(pdir, p))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--max-stretch", type=float, default=0.18,
                    help="refuse if |scale-1| exceeds this (default 0.18 = 18%%)")
    ap.add_argument("--tail", type=float, default=0.4, help="seconds of picture after the last word")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    pdir = os.path.abspath(a.dir)
    jpath = os.path.join(pdir, "project.json")
    with open(jpath) as f:
        proj = json.load(f)

    shots = [s for s in (proj.get("shots") or []) if s.get("include", True)]
    if not shots:
        raise SystemExit("no shots to retime")
    vo = rel(pdir, (proj.get("audio") or {}).get("vo"))
    if not vo or not os.path.exists(vo):
        raise SystemExit("audio.vo is missing — run shorts-audio first")

    vo_dur = probe(vo)
    target = vo_dur + a.tail
    picture = round(sum(float(s.get("duration") or 0) for s in shots), 3)
    if picture <= 0:
        raise SystemExit("shots have no durations")

    scale = target / picture
    cap = (proj.get("spec") or {}).get("hard_cap_seconds", 59)

    print(f"voiceover : {vo_dur:.2f}s")
    print(f"picture   : {picture:.2f}s")
    print(f"target    : {target:.2f}s  (vo + {a.tail:.2f}s tail)")
    print(f"scale     : {scale:.4f}  ({(scale - 1) * 100:+.1f}%)")

    if abs(scale - 1.0) > a.max_stretch:
        raise SystemExit(
            f"\nThe mismatch is {(scale - 1) * 100:+.1f}%, past the {a.max_stretch * 100:.0f}% limit.\n"
            "Scaling this far would wreck the cut rhythm. Instead:\n"
            "  - narration too long  -> cut words from the script and regenerate the voiceover\n"
            "  - narration too short -> add shots, or lengthen the REVEAL\n"
            "Then run this again. Override with --max-stretch if you know what you are doing.")
    if target > cap:
        raise SystemExit(f"\nRetimed length would be {target:.2f}s, over the {cap}s hard cap. "
                         "Cut words from the script and regenerate the voiceover.")

    if a.dry_run:
        print("\n(dry run — nothing written)")
        return

    t = 0.0
    for s in shots:
        d = round(float(s.get("duration") or 0) * scale, 3)
        s["duration"] = d
        s["in"] = round(t, 3)
        t = round(t + d, 3)
        s["out"] = round(t, 3)

    lines = ((proj.get("script") or {}).get("lines")) or []
    for ln in lines:
        for k in ("in", "out"):
            if ln.get(k) is not None:
                ln[k] = round(float(ln[k]) * scale, 3)

    sfx = ((proj.get("audio") or {}).get("sfx")) or []
    for fx in sfx:
        if fx.get("at") is not None:
            fx["at"] = round(float(fx["at"]) * scale, 3)

    if not isinstance(proj.get("assembly"), dict):
        proj["assembly"] = {}
    proj["assembly"]["retimed_to_vo"] = {"vo_seconds": round(vo_dur, 3),
                                         "scale": round(scale, 4),
                                         "timeline_seconds": round(t, 3)}
    with open(jpath, "w") as f:
        json.dump(proj, f, indent=2, ensure_ascii=False)

    print(f"\nOK  {len(shots)} shots, {len(lines)} script lines, {len(sfx)} SFX rescaled")
    print(f"    new timeline: {t:.2f}s")
    print("    captions must be rebuilt:  python3 captions.py <project-dir>")


if __name__ == "__main__":
    main()
