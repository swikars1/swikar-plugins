#!/usr/bin/env python3
"""
qc.py - verify the exported video actually meets spec before it goes anywhere.

Checks duration, resolution, aspect, fps, codecs, and measured loudness.

Usage: qc.py <project-dir> [--file FILE]
"""
import argparse, json, os, subprocess, sys, re


def ffprobe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json",
                        "-show_format", "-show_streams", path],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"ffprobe failed on {path}")
    return json.loads(r.stdout)


def measure_loudness(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path,
                        "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"\{[^{]*input_i[^}]*\}", r.stderr, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError:
        return None


def main():
    import shutil as _sh
    missing = [b for b in ("ffmpeg", "ffprobe") if not _sh.which(b)]
    if missing:
        raise SystemExit(f"{' and '.join(missing)} not found on PATH.")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir"); ap.add_argument("--file")
    a = ap.parse_args()
    pdir = os.path.abspath(a.dir)
    with open(os.path.join(pdir, "project.json")) as f:
        proj = json.load(f)
    spec = proj.get("spec", {})
    out_rel = (proj.get("assembly") or {}).get("output")
    if a.file:
        path = a.file
    elif out_rel:
        path = out_rel if os.path.isabs(out_rel) else os.path.join(pdir, out_rel)
    else:
        raise SystemExit("no exported file recorded in assembly.output — run assemble.py first")
    if not os.path.isfile(path):
        raise SystemExit(f"exported file not found: {path} — run assemble.py first")

    info = ffprobe(path)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"])
    checks, fails = [], 0

    def chk(name, ok, got, want):
        nonlocal fails
        checks.append({"check": name, "ok": bool(ok), "got": got, "want": want})
        if not ok: fails += 1

    cap = spec.get("hard_cap_seconds", 59)
    chk("duration under cap", dur <= cap, f"{dur:.2f}s", f"<= {cap}s")
    chk("duration sensible", dur >= 30, f"{dur:.2f}s", ">= 30s")
    chk("resolution", v and v["width"] == spec.get("width", 1080) and v["height"] == spec.get("height", 1920),
        f"{v['width']}x{v['height']}" if v else "none", f"{spec.get('width',1080)}x{spec.get('height',1920)}")
    if v:
        num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
        fps = round(float(num) / float(den or 1), 2)
        chk("fps", abs(fps - spec.get("fps", 30)) < 0.5, fps, spec.get("fps", 30))
        chk("video codec", v["codec_name"] == "h264", v["codec_name"], "h264")
        chk("pixel format", v.get("pix_fmt") == "yuv420p", v.get("pix_fmt"), "yuv420p")
    chk("audio codec", au is not None and au.get("codec_name") == "aac",
        au.get("codec_name") if au else "no audio stream", "aac")

    loud = measure_loudness(path)
    if loud is None:
        # A measurement that did not happen is not a pass. Fail loudly.
        chk("loudness measured", False, "ffmpeg returned no loudnorm data",
            "a parseable measurement")
    else:
        i = float(loud.get("input_i", 0)); tp = float(loud.get("input_tp", 0))
        chk("loudness", abs(i - spec.get("loudness_lufs", -14.0)) <= 1.5, f"{i:.1f} LUFS",
            f"{spec.get('loudness_lufs',-14.0)} ±1.5")
        chk("true peak", tp <= spec.get("true_peak_db", -1.0) + 0.3, f"{tp:.1f} dBTP",
            f"<= {spec.get('true_peak_db',-1.0)}")

    # Did the render match the plan?
    asm = proj.get("assembly") or {}
    if asm.get("timeline_seconds"):
        planned = float(asm["timeline_seconds"])
        chk("matches planned timeline", abs(dur - planned) <= 0.25,
            f"{dur:.2f}s", f"{planned:.2f}s ±0.25")

    print(json.dumps({"file": path, "ok": fails == 0, "failures": fails, "checks": checks}, indent=2))
    sys.exit(0 if fails == 0 else 2)


if __name__ == "__main__":
    main()
