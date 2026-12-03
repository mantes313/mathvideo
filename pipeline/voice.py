"""Balso pritaikymas video.
1) python3 voice.py split balsas.mp3 v1 lt   -> suranda pauzes, išsaugo timings_v1_lt.json ir segmentų failus
2) ./r3.sh V1 lt                              -> perrenderina video pagal tikras balso trukmes
3) python3 voice.py mix v1 lt video.mp4 out.mp4 -> uždeda balso segmentus ten, kur prasideda kiekviena scena
"""
import json, os, re, subprocess, sys
from scripts3 import VIDEOS

HERE = os.path.dirname(os.path.abspath(__file__))


def silences(path, noise="-35dB", dur=0.35):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=noise={noise}:d={dur}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
    return list(zip(st, en)), total


def split(path, vid, lang):
    keys = [s["key"] for s in VIDEOS[vid]]
    n = len(keys)
    for dur in (0.6, 0.5, 0.45, 0.4, 0.35, 0.3, 0.25):
        sil, total = silences(path, dur=dur)
        inner = [(a, b) for a, b in sil if a > 0.15 and b < total - 0.15]
        if len(inner) >= n - 1:
            break
    # paimam n-1 ilgiausias pauzes kaip ribas tarp pastraipų
    cuts = sorted(sorted(inner, key=lambda p: p[1] - p[0], reverse=True)[:n - 1])
    if len(cuts) != n - 1:
        sys.exit(f"Rasta {len(cuts)} pauzių, reikia {n-1}. Sugeneruok balsą su aiškesnėmis pauzėmis tarp pastraipų.")
    bounds, start = [], (sil[0][1] if sil and sil[0][0] < 0.05 else 0.0)
    for a, b in cuts:
        bounds.append((start, a)); start = b
    end = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    bounds.append((start, end))
    os.makedirs(os.path.join(HERE, "voice", f"{vid}_{lang}"), exist_ok=True)
    timings = {}
    for k, (a, b) in zip(keys, bounds):
        out = os.path.join(HERE, "voice", f"{vid}_{lang}", f"{k}.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-ss", str(a), "-to", str(b), "-ar", "44100", "-ac", "1", out], check=True)
        timings[k] = round(b - a, 3)
    json.dump(timings, open(os.path.join(HERE, f"timings_{vid}_{lang}.json"), "w"), indent=1)
    print(json.dumps(timings, indent=1))


def mix(vid, lang, video, out):
    marks = json.load(open(os.path.join(HERE, f"marks_{vid}_{lang}.json")))
    keys = [s["key"] for s in VIDEOS[vid]]
    inputs, filters = ["-i", video], []
    for i, k in enumerate(keys, start=1):
        inputs += ["-i", os.path.join(HERE, "voice", f"{vid}_{lang}", f"{k}.wav")]
        ms = int((marks[k] + 0.15) * 1000)
        filters.append(f"[{i}:a]adelay={ms}|{ms},volume=1.0[v{i}]")
    vs = "".join(f"[v{i}]" for i in range(1, len(keys) + 1))
    filters.append(f"[0:a]volume=0.35[sfx]")
    filters.append(f"[sfx]{vs}amix=inputs={len(keys)+1}:normalize=0:duration=first,alimiter=limit=0.9[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(filters),
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", out], check=True)
    print("ok", out)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "split":
        split(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "mix":
        mix(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
