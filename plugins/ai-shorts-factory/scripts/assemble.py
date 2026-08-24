#!/usr/bin/env python3
"""
assemble.py - the ffmpeg edit engine for the AI Shorts Factory.

Turns a project.json (shots + audio) into a finished, spec-compliant 9:16 MP4.

  1. Normalises every shot to 1080x1920 / 30fps at its exact scripted duration.
     - a clip_file is trimmed from trim_start
     - an image_file gets a slow zoompan push (a free, artefact-free camera move)
  2. Concatenates the segments.
  3. Mixes audio: voiceover + music (sidechain-ducked under the VO) + timed SFX.
  4. Burns the caption file if one exists.
  5. Normalises loudness to the target LUFS and encodes.

Usage:
  assemble.py <project-dir> [--out FILE] [--no-captions] [--dry-run] [--keep-temp]
"""
import argparse, json, os, shlex, subprocess, sys, tempfile, shutil

def preflight():
    import shutil as _sh
    missing = [b for b in ("ffmpeg", "ffprobe") if not _sh.which(b)]
    if missing:
        raise SystemExit(
            f"{' and '.join(missing)} not found on PATH. The edit engine needs ffmpeg.\n"
            "In Claude's cloud sandbox it is preinstalled; if you moved this plugin elsewhere, "
            "install ffmpeg and re-run.")


def f_num(d, key, default=0.0):
    """Tolerate missing AND explicit-null numeric fields."""
    v = d.get(key)
    return float(default) if v is None else float(v)


def run(cmd, log=None, check=True):
    if log:
        log.write("$ " + " ".join(shlex.quote(c) for c in cmd) + "\n")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if log:
        log.write(r.stdout[-4000:]); log.write(r.stderr[-8000:]); log.write("\n")
    if check and r.returncode != 0:
        sys.stderr.write(r.stderr[-4000:])
        raise SystemExit(f"ffmpeg failed ({r.returncode}): {' '.join(cmd[:6])} ...")
    return r


def probe_duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"ffprobe could not read {path}: {r.stderr.strip()[:300]}")
    try:
        return float(r.stdout.strip())
    except ValueError:
        raise SystemExit(f"ffprobe returned no duration for {path} — is it a valid media file?")


def rel(pdir, p):
    if not p:
        return None
    return p if os.path.isabs(p) else os.path.join(pdir, p)


def build_segment(shot, pdir, tmp, spec, log):
    """Render one shot to a normalised, silent MP4 of exactly `duration` seconds."""
    W, H, FPS = spec["width"], spec["height"], spec["fps"]
    sid = shot.get("id") or f"shot{shot.get('index', '?')}"
    if shot.get("duration") is None:
        raise SystemExit(f"shot {sid} has no 'duration' — every shot needs one (see references/pipeline.md)")
    dur = round(f_num(shot, "duration"), 3)
    out = os.path.join(tmp, f"seg_{sid}.mp4")
    clip = rel(pdir, shot.get("clip_file"))
    img = rel(pdir, shot.get("image_file"))

    # Intermediates are re-encoded at the end, so speed beats size here.
    common = ["-an", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "16",
              "-pix_fmt", "yuv420p", "-r", str(FPS), "-video_track_timescale", "90000", out, "-y"]

    if clip and os.path.exists(clip):
        src = probe_duration(clip)
        start = f_num(shot, "trim_start", 0.0)
        if start + dur > src + 0.05:                 # not enough footage -> take the tail
            start = max(0.0, src - dur)
        vf = [f"scale={W}:{H}:force_original_aspect_ratio=increase",
              f"crop={W}:{H}", f"fps={FPS}"]
        if src + 0.05 < dur:
            # Clip is genuinely shorter than the shot: freeze the last frame to fill,
            # rather than silently shortening the whole video.
            vf.append(f"tpad=stop_mode=clone:stop_duration={dur - src + 0.2:.3f}")
            warn = f"  ! {sid}: clip is {src:.2f}s but shot is {dur:.2f}s — last frame frozen to fill"
            print(warn); log.write(warn + "\n")
        vf.append("setsar=1")
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error",
               "-ss", f"{start:.3f}", "-i", clip,
               "-vf", ",".join(vf), "-t", f"{dur:.3f}"] + common
        used = f"clip @{start:.2f}s"
    elif img and os.path.exists(img):
        z_end = f_num(shot, "still_zoom", 1.12) or 1.12
        frames = max(2, int(round(dur * FPS)))
        step = (z_end - 1.0) / frames
        # Crop to 9:16 FIRST -- a 16:9 still would otherwise be squashed into the
        # vertical frame. Then a 2x upscale before zoompan, the standard fix for its
        # 1px jitter, without the 4x cost that makes long videos crawl.
        vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,"
              f"crop={W*2}:{H*2},"
              f"zoompan=z='min(zoom+{step:.6f},{z_end})':d={frames}"
              f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},"
              f"setsar=1")
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error",
               "-loop", "1", "-t", f"{dur:.3f}", "-i", img,
               "-vf", vf, "-t", f"{dur:.3f}"] + common
        used = "still + push"
    else:
        raise SystemExit(f"shot {sid}: neither clip_file nor image_file exists on disk "
                         f"(clip={shot.get('clip_file')!r}, image={shot.get('image_file')!r})")

    run(cmd, log)
    actual = probe_duration(out)
    if abs(actual - dur) > 0.08:
        msg = f"  ! {sid}: rendered {actual:.2f}s but declared {dur:.2f}s"
        print(msg); log.write(msg + "\n")
    return out, used


def build_audio(proj, pdir, tmp, spec, log, video_dur):
    """Mix VO + ducked music + timed SFX into one WAV."""
    a = proj.get("audio") or {}
    vo = rel(pdir, a.get("vo"))
    music = rel(pdir, (a.get("music") or {}).get("file") if isinstance(a.get("music"), dict) else a.get("music"))
    sfx = a.get("sfx") or []

    if not vo or not os.path.exists(vo):
        raise SystemExit("audio.vo is missing or the file does not exist — run shorts-audio first")

    vo_dur = probe_duration(vo)
    if vo_dur > video_dur + 0.25:
        raise SystemExit(
            f"The voiceover is {vo_dur:.2f}s but the picture timeline is only {video_dur:.2f}s.\n"
            f"Assembling now would cut the narration off mid-sentence.\n"
            f"Fix it with:  python3 {os.path.join(os.path.dirname(os.path.abspath(__file__)), 'retime.py')} <project-dir>\n"
            f"(or shorten the script / lengthen shots by {vo_dur - video_dur:.2f}s).")
    if vo_dur < video_dur - 1.5:
        print(f"  ! voiceover is {video_dur - vo_dur:.2f}s shorter than the picture — "
              f"the tail will be music/SFX only. Run retime.py if that is not deliberate.")

    inputs, filters, labels = [], [], []
    idx = 0

    inputs += ["-i", vo]
    vo_gain = float(a.get("vo_gain_db", 0.0))
    filters.append(f"[{idx}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
                   f"volume={vo_gain}dB,apad,atrim=0:{video_dur:.3f},asetpts=N/SR/TB[vo]")
    vo_label = "[vo]"
    idx += 1

    sfx_labels = []
    for i, s in enumerate(sfx):
        f = rel(pdir, s.get("file"))
        if not f or not os.path.exists(f):
            log.write(f"skip missing sfx: {s.get('file')}\n"); continue
        at_ms = int(round(float(s.get("at", 0)) * 1000))
        gain = float(s.get("gain_db", -6.0))
        inputs += ["-i", f]
        lbl = f"[sx{i}]"
        filters.append(f"[{idx}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
                       f"volume={gain}dB,adelay={at_ms}|{at_ms}{lbl}")
        sfx_labels.append(lbl); idx += 1

    music_label = None
    if music and os.path.exists(music):
        mg = float(a.get("music_gain_db", -20.0))
        inputs += ["-stream_loop", "-1", "-i", music]
        filters.append(f"[{idx}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
                       f"volume={mg}dB,atrim=0:{video_dur:.3f},asetpts=N/SR/TB,"
                       f"afade=t=out:st={max(0.0, video_dur-1.2):.3f}:d=1.2[mus_raw]")
        # duck the music under the voice
        filters.append(f"[vo]asplit=2[vo_out][vo_sc]")
        filters.append(f"[mus_raw][vo_sc]sidechaincompress="
                       f"threshold=0.05:ratio=8:attack=20:release=350:makeup=1[mus]")
        vo_label = "[vo_out]"; music_label = "[mus]"; idx += 1

    mix_in = [vo_label] + sfx_labels + ([music_label] if music_label else [])
    n = len(mix_in)
    filters.append("".join(mix_in) + f"amix=inputs={n}:duration=first:normalize=0:dropout_transition=0[mixed]")
    filters.append(f"[mixed]alimiter=limit=0.95,aresample=48000[aout]")

    out = os.path.join(tmp, "mix.wav")
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error"] + inputs + \
          ["-filter_complex", ";".join(filters), "-map", "[aout]",
           "-t", f"{video_dur:.3f}", "-c:a", "pcm_s16le", out, "-y"]
    run(cmd, log)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--out")
    ap.add_argument("--no-captions", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--keep-temp", action="store_true")
    ap.add_argument("--preset", default="medium",
                    help="x264 preset for the FINAL encode (veryfast for speed, slow for size)")
    args = ap.parse_args()
    preflight()

    pdir = os.path.abspath(args.dir)
    with open(os.path.join(pdir, "project.json")) as f:
        proj = json.load(f)

    spec = proj.get("spec", {})
    spec.setdefault("width", 1080); spec.setdefault("height", 1920); spec.setdefault("fps", 30)
    spec.setdefault("loudness_lufs", -14.0); spec.setdefault("true_peak_db", -1.0)

    shots = [s for s in (proj.get("shots") or []) if s.get("include", True)]
    if not shots:
        raise SystemExit("no shots to assemble")

    for i, sh in enumerate(shots):
        sh.setdefault("index", i + 1)
    total = round(sum(f_num(s, "duration") for s in shots), 3)
    cap = spec.get("hard_cap_seconds", 59)
    print(f"shots={len(shots)}  timeline={total}s  cap={cap}s")
    if total > cap:
        raise SystemExit(f"timeline is {total}s, over the {cap}s hard cap — trim shots before assembling")

    if args.dry_run:
        for s in shots:
            src = s.get("clip_file") or s.get("image_file") or "MISSING"
            print(f"  {str(s.get('id','?')):>4} {s.get('phase',''):<8} "
                  f"{f_num(s,'duration'):>5.2f}s  {src}")
        return

    os.makedirs(os.path.join(pdir, "export"), exist_ok=True)
    os.makedirs(os.path.join(pdir, "logs"), exist_ok=True)
    out = args.out or os.path.join(pdir, "export", f"{proj.get('slug','video')}-final.mp4")
    tmp = tempfile.mkdtemp(prefix="shorts_")
    logpath = os.path.join(pdir, "logs", "assemble.log")

    try:
        with open(logpath, "w") as log:
            segs = []
            for s in shots:
                p, how = build_segment(s, pdir, tmp, spec, log)
                segs.append(p)
                print(f"  segment {str(s.get('id','?')):>4} {f_num(s,'duration'):>5.2f}s  ({how})")

            listfile = os.path.join(tmp, "concat.txt")
            with open(listfile, "w") as lf:
                for p in segs:
                    lf.write(f"file '{p}'\n")
            silent = os.path.join(tmp, "silent.mp4")
            run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0",
                 "-i", listfile, "-c", "copy", silent, "-y"], log)
            vdur = probe_duration(silent)
            print(f"  concatenated -> {vdur:.2f}s")

            mix = build_audio(proj, pdir, tmp, spec, log, vdur)
            print("  audio mixed")

            vf = []
            capfile = rel(pdir, (proj.get("assembly") or {}).get("caption_file")) \
                      or os.path.join(pdir, "captions", "captions.ass")
            if not args.no_captions and os.path.exists(capfile):
                vf.append("subtitles=" + capfile.replace("\\", "/").replace(":", r"\:").replace("'", r"\'"))
                print("  captions burned in")
            vfilter = ",".join(vf) if vf else None

            cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", silent, "-i", mix]
            if vfilter:
                cmd += ["-vf", vfilter]
            cmd += ["-af", f"loudnorm=I={spec['loudness_lufs']}:TP={spec['true_peak_db']}:LRA=11",
                    "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "libx264", "-preset", args.preset, "-crf", "19", "-pix_fmt", "yuv420p",
                    "-profile:v", "high", "-level", "4.1",
                    "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                    "-movflags", "+faststart", "-shortest", out, "-y"]
            run(cmd, log)

        if not isinstance(proj.get("assembly"), dict):
            proj["assembly"] = {}
        rendered = round(probe_duration(out), 3)
        proj["assembly"].update({"output": os.path.relpath(out, pdir),
                                 "timeline_seconds": total,
                                 "rendered_seconds": rendered,
                                 "drift_seconds": round(rendered - total, 3)})
        if abs(rendered - total) > 0.2:
            print(f"  ! rendered {rendered:.2f}s vs planned {total:.2f}s "
                  f"({rendered - total:+.2f}s) — check the warnings above")
        with open(os.path.join(pdir, "project.json"), "w") as f:
            json.dump(proj, f, indent=2, ensure_ascii=False)

        print(f"\nOK  {out}  ({rendered:.2f}s)")
        print(f"log {logpath}")
    finally:
        if args.keep_temp:
            print(f"temp kept: {tmp}")
        else:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
