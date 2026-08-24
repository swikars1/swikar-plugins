#!/usr/bin/env python3
"""
regress.py - adversarial checks on the pipeline's failure paths.

selftest.py proves the happy path renders. This proves the *unhappy* paths behave:
malformed shots, a voiceover that overruns the picture, clips shorter than their shot,
null fields the schema permits, gate enforcement, caption edge cases.

Requires a completed selftest project to borrow media from, so run:
    selftest.py --keep && regress.py

Usage: regress.py [--src /tmp/shorts-selftest]
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
S = sys.executable
fails = []


def t(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + str(detail)[:220]) if not cond else ""))
    if not cond:
        fails.append(name)


def sh(*a):
    return subprocess.run([S] + [os.path.join(HERE, a[0])] + list(a[1:]),
                          capture_output=True, text=True)


def load(d):
    return json.load(open(f"{d}/project.json"))


def dump(d, p):
    json.dump(p, open(f"{d}/project.json", "w"), indent=2)


def mk():
    d = tempfile.mkdtemp(prefix="regress_")
    sh("project.py", "init", d, "--slug", "r", "--force")
    return d


def secs(v):
    h, m, s = v.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="/tmp/shorts-selftest")
    a = ap.parse_args()
    src = a.src
    if not os.path.isdir(src):
        raise SystemExit(f"no selftest project at {src}. Run:  selftest.py --keep")

    # --- validation: malformed shots produce messages, not tracebacks ---
    d = mk(); p = load(d)
    p["shots"] = [{"id": "A", "duration": 40, "image_file": "x.png"},
                  {"id": "B", "duration": 40, "include": False, "image_file": "x.png"}]
    p["audio"]["vo"] = "v.wav"; dump(d, p)
    t("check ignores include:false",
      "over the 59s hard cap" not in sh("project.py", "check", d, "--stage", "assemble").stdout)

    d = mk(); p = load(d); p["shots"] = [{"duration": 40}]; p["audio"]["vo"] = "v.wav"; dump(d, p)
    r = sh("project.py", "check", d, "--stage", "assemble")
    t("shot without id -> message", "no 'id'" in r.stdout and not r.stderr.strip(), r.stderr)

    d = mk(); p = load(d); p["shots"] = [{"id": "A"}]; p["audio"]["vo"] = "v.wav"; dump(d, p)
    t("shot without duration -> message",
      "no 'duration'" in sh("project.py", "check", d, "--stage", "assemble").stdout)

    # --- gates actually gate ---
    d = mk(); p = load(d); p["gates"]["script"] = "pending"
    p["shots"] = [{"id": "A", "duration": 2}]; dump(d, p)
    t("visuals blocked without script gate",
      "script gate not approved" in sh("project.py", "check", d, "--stage", "visuals").stdout)

    d = mk(); p = load(d); p["gates"]["first_look"] = "pending"
    p["shots"] = [{"id": "A", "duration": 2, "image_file": "i.png"}]; dump(d, p)
    t("motion blocked without first_look",
      "first_look gate not approved" in sh("project.py", "check", d, "--stage", "motion").stdout)

    t("channel.voice_id slot exists",
      isinstance(load(mk()).get("channel"), dict) and "voice_id" in load(mk())["channel"])

    # --- null fields the schema permits ---
    d2 = tempfile.mkdtemp(prefix="regressA_") + "/p"; shutil.copytree(src, d2); p = load(d2)
    keep = [s for s in p["shots"] if s.get("image_file")][:4]
    for s_ in keep:
        s_["still_zoom"] = None; s_["clip_file"] = None; s_["duration"] = 3.0
    p["shots"] = keep; dump(d2, p)
    sh("retime.py", d2, "--max-stretch", "5"); sh("captions.py", d2)
    r = sh("assemble.py", d2, "--preset", "ultrafast")
    t("still_zoom:null survives", r.returncode == 0, r.stderr)

    # --- the two clocks ---
    d3 = tempfile.mkdtemp(prefix="regressB_") + "/p"; shutil.copytree(src, d3); p = load(d3)
    for s_ in p["shots"]:
        s_["duration"] = 0.8
    dump(d3, p)
    r = sh("assemble.py", d3, "--preset", "ultrafast", "--no-captions")
    t("VO longer than picture is refused, not truncated",
      r.returncode != 0 and "cut the narration off" in (r.stderr + r.stdout))
    t("retime refuses an absurd stretch", sh("retime.py", d3).returncode != 0)
    t("retime works with an explicit override",
      sh("retime.py", d3, "--max-stretch", "5").returncode == 0)
    t("assemble succeeds after retime",
      sh("assemble.py", d3, "--preset", "ultrafast", "--no-captions").returncode == 0)

    # --- a clip shorter than its shot must fill, not shorten the video ---
    d4 = tempfile.mkdtemp(prefix="regressC_") + "/p"; shutil.copytree(src, d4); p = load(d4)
    p["shots"] = [s for s in p["shots"] if s.get("clip_file")][:3]
    for s_ in p["shots"]:
        s_["duration"] = 8.0; s_["trim_start"] = 0
    dump(d4, p)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", f"{d4}/audio/vo.wav",
                    "-t", "23.5", f"{d4}/audio/vo24.wav", "-y"], check=True)
    p = load(d4); p["audio"]["vo"] = "audio/vo24.wav"
    p["assembly"] = {"retimed_to_vo": True}; dump(d4, p)
    r = sh("assemble.py", d4, "--preset", "ultrafast", "--no-captions")
    t("short clip freeze-fills to full length",
      r.returncode == 0 and "frozen to fill" in r.stdout
      and abs(load(d4)["assembly"]["rendered_seconds"] - 24.0) < 0.6, r.stdout[-200:])

    # --- captions ---
    d5 = mk(); p = load(d5)
    p["script"] = {"lines": [{"in": 0, "out": 4, "text": "4,000 tangles opened one by one"}]}
    dump(d5, p)
    sh("captions.py", d5, "--chunk", "4")
    txt = open(f"{d5}/captions/captions.ass").read()
    t("digits are highlighted", re.search(r"\\c&H[0-9A-F]{8}\}4,000", txt) is not None)
    t("'one by one' is NOT highlighted", re.search(r"\\c&H[0-9A-F]{8}\}one\b", txt) is None)
    t("captions warn when not retimed", "warning" in sh("captions.py", d5).stdout)

    cwd = os.getcwd(); os.chdir(d5)
    r = subprocess.run([S, os.path.join(HERE, "captions.py"), d5, "--out", "c.ass"],
                       capture_output=True, text=True)
    os.chdir(cwd)
    t("--out accepts a bare filename", r.returncode == 0, r.stderr)

    d6 = mk(); p = load(d6)
    p["script"] = {"lines": [{"in": 0, "out": 5, "text": "first line here"},
                             {"in": 2, "out": 6, "text": "second line here"}]}
    dump(d6, p)
    sh("captions.py", d6)
    ev = [l for l in open(f"{d6}/captions/captions.ass").read().splitlines() if l.startswith("Dialogue")]
    sp = [(secs(l.split(",")[1]), secs(l.split(",")[2])) for l in ev]
    t("overlapping script lines are clamped",
      not any(sp[i][1] > sp[i + 1][0] + 1e-3 for i in range(len(sp) - 1)))

    # --- misc ---
    d7 = mk(); r = sh("qc.py", d7)
    t("qc without an export -> message", r.returncode != 0 and "assembly.output" in (r.stderr + r.stdout))
    d8 = mk()
    t("init refuses to clobber without --force", sh("project.py", "init", d8, "--slug", "x").returncode != 0)

    print("\n" + ("REGRESS PASS" if not fails else f"REGRESS FAIL: {fails}"))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
