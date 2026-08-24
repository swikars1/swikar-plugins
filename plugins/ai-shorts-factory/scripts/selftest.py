#!/usr/bin/env python3
"""
selftest.py - prove the assembly engine works on this machine.

Builds a throwaway project with synthetic media (coloured stills + moving clips +
tone 'voiceover' + music + SFX), runs captions -> assemble -> qc, and reports.
Run this once after installing the plugin, and any time assembly starts failing.

Usage: selftest.py [--dir /tmp/shorts-selftest] [--keep]
"""
import argparse, json, os, subprocess, sys, shutil, random

HERE = os.path.dirname(os.path.abspath(__file__))

PHASES = [("DECLARE", 2), ("ASSESS", 4), ("ISOLATE", 6), ("PROCESS", 5), ("BUILD", 5), ("REVEAL", 3)]
LINES = [
    (0.0,  2.7,  "Today we remove all 4,000 tangles from this coat."),
    (2.7,  5.4,  "By hand."),
    (5.4,  9.0,  "First we measure the damage with calipers."),
    (9.0, 14.0,  "The worst mat is 38 millimetres thick."),
    (14.0, 20.0, "Each tangle is opened one by one."),
    (20.0, 26.0, "Three thousand, nine hundred to go."),
    (26.0, 31.0, "Six hours later, every strand is conditioned."),
    (31.0, 36.0, "Every single one."),
    (36.0, 40.0, "Now we trim to exactly 4 millimetres."),
    (40.0, 44.0, "No exceptions."),
    (44.0, 52.0, "Four thousand tangles. Gone."),
]

def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-2000:]); raise SystemExit(f"failed: {' '.join(cmd[:5])}")
    return r

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="/tmp/shorts-selftest")
    ap.add_argument("--keep", action="store_true", help="leave the throwaway project on disk")
    a = ap.parse_args()
    d = os.path.abspath(a.dir)
    shutil.rmtree(d, ignore_errors=True)

    sh([sys.executable, os.path.join(HERE, "project.py"), "init", d, "--slug", "selftest"])
    with open(os.path.join(d, "project.json")) as f:
        proj = json.load(f)

    random.seed(7)
    shots, t = [], 0.0
    n = 0
    for phase, count in PHASES:
        per = {"DECLARE": 2.7, "ASSESS": 2.15, "ISOLATE": 2.0, "PROCESS": 2.0,
               "BUILD": 1.6, "REVEAL": 2.7}[phase]
        for _ in range(count):
            n += 1
            sid = f"S{n:02d}"
            use_clip = (n % 3 != 0)            # mix clips and stills to exercise both paths
            hue = (n * 37) % 360
            if use_clip:
                p = os.path.join(d, "clips", f"{sid}.mp4")
                sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
                    "-i", f"testsrc2=size=1080x1920:rate=30:duration=5",
                    "-vf", f"hue=h={hue}", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-t", "5", p, "-y"])
                f_clip, f_img = os.path.relpath(p, d), None
            else:
                p = os.path.join(d, "images", f"{sid}.png")
                sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
                    "-i", f"gradients=size=1080x1920:duration=1:rate=1",
                    "-vf", f"hue=h={hue}", "-frames:v", "1", p, "-y"])
                f_clip, f_img = None, os.path.relpath(p, d)
            shots.append({
                "id": sid, "phase": phase, "in": round(t, 2), "out": round(t + per, 2),
                "duration": per, "shot_type": "MCU", "action": f"{phase} beat {sid}",
                "camera": "slow push in", "clip_file": f_clip, "image_file": f_img,
                "trim_start": 0.8 if f_clip else 0, "include": True,
            })
            t += per

    vo = os.path.join(d, "audio", "vo.wav")
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
        "-i", f"sine=frequency=220:duration={t:.2f}:sample_rate=48000",
        "-af", "tremolo=f=4:d=0.8,volume=-12dB", "-ac", "2", vo, "-y"])
    mus = os.path.join(d, "audio", "music.wav")
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
        "-i", f"anoisesrc=duration={t:.2f}:color=brown:sample_rate=48000",
        "-af", "volume=-6dB", "-ac", "2", mus, "-y"])
    sfx = []
    for i, at in enumerate([3.0, 8.0, 15.5, 22.0, 29.0, 37.0, 44.5]):
        p = os.path.join(d, "audio", "sfx", f"hit{i}.wav")
        sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
            "-i", "sine=frequency=900:duration=0.12:sample_rate=48000",
            "-af", "afade=t=out:st=0.02:d=0.1", "-ac", "2", p, "-y"])
        sfx.append({"file": os.path.relpath(p, d), "at": at, "gain_db": -8, "label": f"hit{i}"})

    # One deliberately 16:9 still, to prove the aspect-crop path works.
    wide = os.path.join(d, "images", "WIDE_TEST.png")
    sh(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi",
        "-i", "testsrc2=size=1920x1080:duration=1:rate=1", "-frames:v", "1", wide, "-y"])
    shots[2]["clip_file"] = None
    shots[2]["image_file"] = os.path.relpath(wide, d)

    proj["shots"] = shots
    proj["script"] = {"target_seconds": round(t, 2),
                      "word_count": sum(len(x[2].split()) for x in LINES),
                      "lines": [{"in": s, "out": e, "text": tx, "phase": "AUTO"} for s, e, tx in LINES]}
    proj["audio"] = {"vo": os.path.relpath(vo, d), "music": os.path.relpath(mus, d),
                     "sfx": sfx, "music_gain_db": -20, "vo_gain_db": 0}
    with open(os.path.join(d, "project.json"), "w") as f:
        json.dump(proj, f, indent=2)

    print(f"\n== built synthetic project: {len(shots)} shots, {t:.2f}s ==\n")
    subprocess.run([sys.executable, os.path.join(HERE, "project.py"), "check", d,
                    "--stage", "assemble"], capture_output=True, text=True)
    rt = subprocess.run([sys.executable, os.path.join(HERE, "retime.py"), d],
                        capture_output=True, text=True)
    print(rt.stdout or rt.stderr[-800:])
    if rt.returncode != 0: raise SystemExit("retime failed")
    cr = subprocess.run([sys.executable, os.path.join(HERE, "captions.py"), d],
                        capture_output=True, text=True)
    print(cr.stdout or cr.stderr[-1500:])
    if cr.returncode != 0: raise SystemExit("captions failed")
    r = subprocess.run([sys.executable, os.path.join(HERE, "assemble.py"), d],
                       capture_output=True, text=True)
    print(r.stdout); sys.stderr.write(r.stderr[-3000:])
    if r.returncode != 0: raise SystemExit("assemble failed")
    q = subprocess.run([sys.executable, os.path.join(HERE, "qc.py"), d], capture_output=True, text=True)
    print(q.stdout)
    if a.keep:
        print(f"(project kept at {d} for inspection)")
    else:
        shutil.rmtree(d, ignore_errors=True)
        print(f"(cleaned up {d} — pass --keep to inspect it)")
    print("SELFTEST PASS" if q.returncode == 0 else "SELFTEST FAIL")
    sys.exit(q.returncode)

if __name__ == "__main__":
    main()
