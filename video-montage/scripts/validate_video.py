#!/usr/bin/env python3
"""BIBO DIGITAL video validator — bundled script of the video-montage skill.
Checks an export against the house spec and prints PASS/FAIL per item.
Usage: validate_video.py <file.mp4>"""
import json, subprocess, sys

def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "stream=codec_type,width,height,avg_frame_rate",
                          "-show_entries", "format=duration,size",
                          "-of", "json", path], capture_output=True, text=True)
    return json.loads(out.stdout)

def loudness(path):
    out = subprocess.run(["ffmpeg", "-i", path, "-af", "loudnorm=print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True)
    txt = out.stderr
    i = txt.rfind("{")
    return json.loads(txt[i:txt.rfind("}") + 1]) if i >= 0 else {}

def main():
    path = sys.argv[1]
    d = probe(path)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    has_audio = any(s["codec_type"] == "audio" for s in d["streams"])
    dur = float(d["format"]["duration"])
    num, den = v["avg_frame_rate"].split("/")
    fps = float(num) / float(den) if float(den) else 0
    loud = loudness(path)
    lufs = float(loud.get("input_i", "nan")); tp = float(loud.get("input_tp", "nan"))
    checks = [
        ("dimensions 1080x1920", v["width"] == 1080 and v["height"] == 1920),
        ("fps 30", abs(fps - 30) < 0.6),
        ("duration 12-20s (loop-designed rule, 2026-12-09 realignment)", 12 <= dur <= 20),
        ("audio stream present (never post muted)", has_audio),
        ("loudness -14 LUFS ±1", abs(lufs + 14) <= 1),
        ("true peak <= -1 dBTP", tp <= -1.0),
    ]
    ok = True
    for name, passed in checks:
        print(("PASS " if passed else "FAIL ") + name)
        ok = ok and passed
    print(f"duration={dur:.2f}s fps={fps:.1f} LUFS={lufs} TP={tp}")
    print("VERDICT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
