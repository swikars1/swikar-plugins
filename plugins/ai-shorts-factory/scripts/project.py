#!/usr/bin/env python3
"""
project.py - shared state for the AI Shorts Factory pipeline.

Every stage reads and writes ONE file: <project>/project.json
That is what lets each skill run standalone or as part of the chain.

CLI:
  project.py init  <dir> --slug SLUG [--target-seconds 52]
  project.py show  <dir> [--section brief|script|shots|audio|package]
  project.py check <dir> --stage STAGE      # validate readiness for a stage
  project.py set   <dir> --stage STAGE      # mark a stage complete
  project.py gate  <dir> --name NAME --status approved|rejected|pending
"""
import argparse, json, os, sys, datetime

SCHEMA_VERSION = "1.0"

STAGES = ["brief", "script", "shotlist", "visuals", "motion", "audio", "assemble", "package"]

# What must exist in project.json before a stage can run.
REQUIREMENTS = {
    "brief":    [],
    "script":   ["brief"],
    "shotlist": ["brief", "script"],
    "visuals":  ["shots"],
    "motion":   ["shots"],
    "audio":    ["script"],
    "assemble": ["shots", "audio"],
    "package":  ["brief", "script"],
}

PHASES = ["DECLARE", "ASSESS", "ISOLATE", "PROCESS", "BUILD", "REVEAL"]

# The 52-second reference build from the playbook.
REFERENCE_BUILD = {
    "DECLARE": {"seconds": 5.4,  "scenes": 2, "words": [12, 14]},
    "ASSESS":  {"seconds": 8.6,  "scenes": 4, "words": [19, 23]},
    "ISOLATE": {"seconds": 12.0, "scenes": 6, "words": [27, 31]},
    "PROCESS": {"seconds": 10.0, "scenes": 5, "words": [22, 26]},
    "BUILD":   {"seconds": 8.0,  "scenes": 5, "words": [17, 21]},
    "REVEAL":  {"seconds": 8.0,  "scenes": 3, "words": [8, 12]},
}


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def path_of(d):
    return os.path.join(d, "project.json")


def load(d):
    p = path_of(d)
    if not os.path.exists(p):
        die(f"No project.json in {d}. Run: project.py init {d} --slug SLUG")
    with open(p) as f:
        return json.load(f)


def save(d, proj):
    proj["updated"] = now()
    with open(path_of(d), "w") as f:
        json.dump(proj, f, indent=2, ensure_ascii=False)


def die(msg, code=1):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(code)


def cmd_init(a):
    if os.path.exists(path_of(a.dir)) and not a.force:
        die(f"project.json already exists in {a.dir} (use --force to overwrite)")
    os.makedirs(a.dir, exist_ok=True)
    for sub in ("plates", "images", "clips", "audio", "audio/sfx", "captions", "export", "logs"):
        os.makedirs(os.path.join(a.dir, sub), exist_ok=True)
    proj = {
        "schema_version": SCHEMA_VERSION,
        "slug": a.slug,
        "created": now(),
        "updated": now(),
        "stage_complete": [],
        "gates": {"script": "pending", "first_look": "pending"},
        "spec": {
            "target_seconds": a.target_seconds,
            "hard_cap_seconds": 59,
            "width": 1080, "height": 1920, "fps": 30,
            "loudness_lufs": -14.0, "true_peak_db": -1.0,
        },
        "reference_build": REFERENCE_BUILD,
        "channel": {"premise": None, "voice_id": None, "title_pattern": None,
                    "consistency_contract": None},
        "brief": None,
        "script": None,
        "shots": [],
        "plates": [],
        "audio": {"vo": None, "music": None, "sfx": []},
        "assembly": None,
        "package": None,
        "credits_spent": [],
    }
    save(a.dir, proj)
    print(json.dumps({"ok": True, "dir": a.dir, "slug": a.slug}, indent=2))


def cmd_show(a):
    proj = load(a.dir)
    print(json.dumps(proj.get(a.section) if a.section else proj, indent=2, ensure_ascii=False))


def cmd_check(a):
    proj = load(a.dir)
    stage = a.stage
    if stage not in REQUIREMENTS:
        die(f"unknown stage '{stage}'. One of: {', '.join(STAGES)}")
    problems = []
    for key in REQUIREMENTS[stage]:
        v = proj.get(key)
        if not v:
            problems.append(f"missing '{key}' — run the {stage_that_produces(key)} stage first")
    problems += _stage_specific(proj, stage)
    ok = not problems
    print(json.dumps({"ok": ok, "stage": stage, "problems": problems}, indent=2))
    sys.exit(0 if ok else 2)


def stage_that_produces(key):
    return {"brief": "shorts-brief", "script": "shorts-script",
            "shots": "shorts-shotlist", "audio": "shorts-audio"}.get(key, key)


def _sid(shot, i):
    return shot.get("id") or f"#{i + 1}"


def _dur(shot):
    v = shot.get("duration")
    return 0.0 if v is None else float(v)


def _stage_specific(proj, stage):
    p = []
    all_shots = proj.get("shots") or []
    # Match assemble.py exactly: excluded shots are not part of the timeline.
    shots = [s for s in all_shots if s.get("include", True)]
    spec = proj.get("spec", {})
    gates = proj.get("gates", {})

    if stage == "script" and gates.get("script") == "rejected":
        p.append("script gate is 'rejected' — revise the brief before regenerating")

    if stage in ("visuals", "motion", "assemble"):
        if not shots:
            p.append("no shots defined (or every shot has include:false)")
        noid = [i for i, s in enumerate(all_shots) if not s.get("id")]
        if noid:
            p.append(f"{len(noid)} shots have no 'id' — every shot needs a unique id like S01")
        nodur = [_sid(s, i) for i, s in enumerate(shots) if s.get("duration") is None]
        if nodur:
            p.append(f"{len(nodur)} shots have no 'duration': {', '.join(nodur[:8])}")

    if stage == "visuals" and gates.get("script") != "approved":
        p.append("script gate not approved — this stage spends credits; get sign-off first")

    if stage == "motion":
        missing = [_sid(s, i) for i, s in enumerate(shots) if not s.get("image_file")]
        if missing:
            p.append(f"{len(missing)} shots have no image yet: {', '.join(missing[:8])}")
        if gates.get("first_look") != "approved":
            p.append("first_look gate not approved — do not spend credits animating yet")

    if stage == "assemble":
        missing = [_sid(s, i) for i, s in enumerate(shots)
                   if not (s.get("clip_file") or s.get("image_file"))]
        if missing:
            p.append(f"{len(missing)} shots have neither clip nor still: {', '.join(missing[:8])}")
        if not (proj.get("audio") or {}).get("vo"):
            p.append("no voiceover file registered in audio.vo")
        total = round(sum(_dur(s) for s in shots), 2)
        cap = spec.get("hard_cap_seconds", 59)
        if total > cap:
            p.append(f"shot durations total {total}s, over the {cap}s hard cap")
        if total < 30:
            p.append(f"shot durations total {total}s — under 30s the structure collapses")
        if not (proj.get("assembly") or {}).get("retimed_to_vo"):
            p.append("NOTE: not retimed to the voiceover yet — run retime.py so the captions "
                     "and SFX share a clock with the narration")
    return p


def cmd_set(a):
    proj = load(a.dir)
    if a.stage not in STAGES:
        die(f"unknown stage '{a.stage}'")
    done = proj.setdefault("stage_complete", [])
    if a.stage not in done:
        done.append(a.stage)
    save(a.dir, proj)
    print(json.dumps({"ok": True, "stage_complete": done}, indent=2))


def cmd_gate(a):
    proj = load(a.dir)
    if a.status not in ("approved", "rejected", "pending"):
        die("status must be approved|rejected|pending")
    proj.setdefault("gates", {})[a.name] = a.status
    save(a.dir, proj)
    print(json.dumps({"ok": True, "gates": proj["gates"]}, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    i = sub.add_parser("init");  i.add_argument("dir"); i.add_argument("--slug", required=True)
    i.add_argument("--target-seconds", type=float, default=52.0); i.add_argument("--force", action="store_true")
    i.set_defaults(func=cmd_init)

    s = sub.add_parser("show");  s.add_argument("dir"); s.add_argument("--section")
    s.set_defaults(func=cmd_show)

    c = sub.add_parser("check"); c.add_argument("dir"); c.add_argument("--stage", required=True)
    c.set_defaults(func=cmd_check)

    t = sub.add_parser("set");   t.add_argument("dir"); t.add_argument("--stage", required=True)
    t.set_defaults(func=cmd_set)

    g = sub.add_parser("gate");  g.add_argument("dir"); g.add_argument("--name", required=True)
    g.add_argument("--status", required=True); g.set_defaults(func=cmd_gate)

    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
