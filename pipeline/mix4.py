"""Galutinis garsas 4+ video: markerio efektai + lo-fi muzika (+ balsas, jei yra).
python3 mix4.py v4 lt out4/V4_lt.mp4 final4/4_sachmatai_lt.mp4 [--voice]"""
import json, os, subprocess, sys
from scripts4 import VIDEOS

HERE = os.path.dirname(os.path.abspath(__file__))


def mix(vid, lang, video, out, voice=False, bed=None, stem=False):
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]))
    inputs = ["-i", video, "-stream_loop", "-1", "-i", os.path.join(HERE, "assets", os.environ.get("MUSIC", "lofi.wav"))]
    music_vol = 0 if stem else (0.10 if (voice or bed) else 0.22)
    filters = [f"[1:a]atrim=0:{dur:.2f},afade=t=out:st={max(dur-1.5,0):.2f}:d=1.5,volume={music_vol}[mus]",
               f"[0:a]apad,atrim=0:{dur:.3f},volume={0 if stem else (0.35 if (voice or bed) else 0.7)}[sfx]"]
    labels = "[sfx][mus]"
    n = 2
    if voice:
        marks = json.load(open(os.path.join(HERE, f"marks4_{vid}_{lang}.json")))
        pf = os.path.join(HERE, f"pre4_{vid}_{lang}.json")
        pre = json.load(open(pf)) if os.path.exists(pf) else {}
        for k in [s["key"] for s in VIDEOS[vid]]:
            inputs += ["-i", os.path.join(HERE, "voice4", f"{vid}_{lang}", f"{k}.wav")]
            ms = max(0, int((marks[k] + 0.15 - pre.get(k, 0)) * 1000))
            filters.append(f"[{n}:a]adelay={ms}|{ms}[v{n}]")
            labels += f"[v{n}]"; n += 1
    filters.append(f"{labels}amix=inputs={n}:normalize=0:duration=first,alimiter=limit=0.9[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(filters),
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", out], check=True)
    print("ok", out)


if __name__ == "__main__":
    mix(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], "--voice" in sys.argv)
