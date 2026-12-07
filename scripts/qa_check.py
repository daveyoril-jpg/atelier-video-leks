#!/usr/bin/env python3
"""Controle qualite d'une video finie. Necessite ffmpeg et ffprobe.

Usage: python3 qa_check.py video.mp4 [--profile vertical|horizontal] [--max-seconds 90]
Sortie: un rapport lisible et un code retour 0 (ok) ou 1 (au moins un echec).
"""
import argparse, json, re, subprocess, sys

PROFILES = {
    "vertical": {"w": 1080, "h": 1920, "lufs": (-16.0, -12.0), "fps": (24, 60)},
    "horizontal": {"w": 1920, "h": 1080, "lufs": (-16.0, -12.0), "fps": (24, 60)},
}

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def probe(path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path])
    if r.returncode != 0:
        sys.exit("ffprobe a echoue: " + r.stderr.strip())
    return json.loads(r.stdout)

def loudness(path):
    r = run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    m = re.search(r"Integrated loudness:\s+I:\s+(-?[\d.]+) LUFS", r.stderr)
    p = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    return (float(m.group(1)) if m else None, float(p.group(1)) if p else None)

def count(path, flt, pattern):
    r = run(["ffmpeg", "-nostats", "-i", path, *flt, "-f", "null", "-"])
    return len(re.findall(pattern, r.stderr))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--profile", choices=PROFILES, default="vertical")
    ap.add_argument("--max-seconds", type=float, default=90)
    a = ap.parse_args()
    prof = PROFILES[a.profile]
    info = probe(a.video)
    vs = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"])
    results = []

    def check(name, ok, detail):
        results.append((name, ok, detail))

    check("flux video present", vs is not None, "")
    if vs:
        w, h = int(vs["width"]), int(vs["height"])
        check("resolution", (w, h) == (prof["w"], prof["h"]), f"{w}x{h}, attendu {prof['w']}x{prof['h']}")
        num, den = vs["r_frame_rate"].split("/")
        fps = float(num) / float(den)
        check("fps", prof["fps"][0] <= fps <= prof["fps"][1], f"{fps:.2f}")
        check("codec video", vs["codec_name"] in ("h264", "hevc"), vs["codec_name"])
    check("duree maximale", dur <= a.max_seconds, f"{dur:.1f}s, max {a.max_seconds:.0f}s")
    check("flux audio present", au is not None, "")
    if au:
        i, tp = loudness(a.video)
        if i is not None:
            check("loudness integree", prof["lufs"][0] <= i <= prof["lufs"][1], f"{i:.1f} LUFS, cible -14")
        if tp is not None:
            check("true peak", tp <= -1.0, f"{tp:.1f} dBFS, max -1.0")
        long_silences = count(a.video, ["-af", "silencedetect=n=-45dB:d=1.5"], r"silence_start")
        check("silences > 1,5 s", long_silences == 0, f"{long_silences} trouve(s)")
    black = count(a.video, ["-vf", "blackdetect=d=0.4:pix_th=0.05"], r"black_start")
    check("ecrans noirs > 0,4 s", black == 0, f"{black} trouve(s)")

    failed = 0
    for name, ok, detail in results:
        print(("OK   " if ok else "ECHEC"), name, "-", detail)
        failed += 0 if ok else 1
    print(f"\n{len(results) - failed}/{len(results)} controles reussis")
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
