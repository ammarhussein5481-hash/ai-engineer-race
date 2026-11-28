#!/usr/bin/env python3
"""Stabilise a shaky clip (ffmpeg vidstab, two passes). usage: stabilise.py <in.mp4> <out.mp4> [--force]
Measures the shake first (frame-to-frame camera jitter after removing the intended pan); calm clips are left alone so
tripod/steady shots don't get the slight zoom stabilising costs. Prints one JSON line: {ok, stabilised, jitter, ...}."""
import sys, os, re, json, subprocess, tempfile, statistics
LM = re.compile(r"\(LM (-?\d+) (-?\d+) ")
def jitter(trf: str) -> float:
    xs: list[float] = []
    ys: list[float] = []
    for line in open(trf):
        if not line.startswith("Frame"): continue
        v = [(int(a), int(b)) for a, b in LM.findall(line)]
        if not v: xs.append(0.0); ys.append(0.0); continue
        xs.append(statistics.median(a for a, _ in v)); ys.append(statistics.median(b for _, b in v))
    if len(xs) < 10: return 0.0
    def hf(s: list[float], k: int = 7) -> float:   # high-frequency part: motion minus its moving average (the intended pan/turn)
        out: list[float] = []
        for i in range(len(s)):
            w = s[max(0, i - k):i + k + 1]; out.append(abs(s[i] - sum(w) / len(w)))
        return sum(out) / len(out)
    return round(hf(xs) + hf(ys), 2)
def main(src: str, out: str, force: bool = False) -> None:
    w = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip() or 1080)
    with tempfile.TemporaryDirectory() as td:
        trf = os.path.join(td, "t.trf")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"vidstabdetect=shakiness=7:accuracy=6:stepsize=8:result={trf}", "-f", "null", "-"], check=True)
        j = jitter(trf); j_norm = round(j * 1080 / max(1, w), 2)   # px of shake per frame at 1080 wide
        if j_norm < 1.6 and not force: print(json.dumps({"ok": True, "stabilised": False, "jitter": j_norm})); return
        vf = f"vidstabtransform=input={trf}:smoothing=18:optzoom=1:zoomspeed=0.2:interpol=bilinear,unsharp=3:3:0.5,format=yuv420p"
        has_a = bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", *(["-c:a", "copy"] if has_a else ["-an"]), "-movflags", "+faststart", out], check=True)
    print(json.dumps({"ok": True, "stabilised": True, "jitter": j_norm}))
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], "--force" in sys.argv)
