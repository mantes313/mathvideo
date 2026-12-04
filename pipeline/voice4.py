"""Rytojaus balsui (4–6 video).
1) python3 voice4.py prompts            -> voice_raw4/prompt_<vid>_<lang>.txt (su [long pause] tarp pastraipų)
2) ElevenLabs: eleven_v4, LT balsas Paulius (P2ePtfAcf2CHJbV9yKzZ), EN Liam (TX3LPaxmHKxFdv7VOQHJ), 1 versija.
   creative_get_flow_run_status rezultatą (su words) išsaugoti; mp3 -> voice_raw4/<vid>_<lang>.mp3
3) python3 voice4.py cut <status.json>  -> voice4/<vid>_<lang>/<key>.wav + timings4_<vid>_<lang>.json
4) ./r4.sh V4 lt ... ; python3 mix4.py v4 lt out4/V4_lt.mp4 final4/4_sachmatai_lt.mp4 --voice
"""
import json, os, subprocess, sys
from scripts4 import VIDEOS

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "voice_raw4")


def prompts():
    os.makedirs(RAW, exist_ok=True)
    for v, segs in VIDEOS.items():
        for L in ("lt", "en"):
            txt = "[warmly] " + " [long pause]\n".join(s[L] for s in segs)
            open(os.path.join(RAW, f"prompt_{v}_{L}.txt"), "w").write(txt)
            print(v, L, len(txt))


def bounds(words):
    segs, cur, i = [], [], 0
    while i < len(words):
        t = words[i]["text"]
        if t == "[long" and i + 1 < len(words) and words[i + 1]["text"] == "pause]":
            if cur: segs.append(cur); cur = []
            i += 2; continue
        if t.startswith("[") and t.endswith("]"):
            i += 1; continue
        cur.append(words[i]); i += 1
    if cur: segs.append(cur)
    return [(s[0]["start"], s[-1]["end"]) for s in segs]


def cut(vk, b):
    """Kerpa per tylos vidurį tarp segmentų, kad nenukirstų žodžių galų, ir prideda trumpus fade."""
    vid, lang = vk.split("_")
    keys = [s["key"] for s in VIDEOS[vid]]
    assert len(keys) == len(b), (vk, len(keys), len(b))
    d = os.path.join(HERE, "voice4", vk); os.makedirs(d, exist_ok=True)
    tim, pre = {}, {}
    for i, (k, (a, e)) in enumerate(zip(keys, b)):
        lo = b[i - 1][1] if i else 0.0
        hi = b[i + 1][0] if i + 1 < len(b) else e + 0.6
        a2 = 0.0 if i == 0 else max((lo + a) / 2, a - 0.4)
        e2 = min((e + hi) / 2, e + 0.35)
        dur = e2 - a2
        af = ("silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.04,areverse,"
              "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,areverse,"
              "afade=t=in:d=0.02,areverse,afade=t=in:d=0.05,areverse")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(RAW, f"{vk}.mp3"), "-ss", f"{a2:.3f}",
                        "-to", f"{e2:.3f}", "-af", af, "-ar", "44100", "-ac", "1", os.path.join(d, f"{k}.wav")], check=True)
        out = os.path.join(d, f"{k}.wav")
        real = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
        tim[k] = round(real, 3); pre[k] = 0.0  # tyla nukirpta, balsas prasideda iškart
    json.dump(tim, open(os.path.join(HERE, f"timings4_{vid}_{lang}.json"), "w"), indent=1)
    json.dump(pre, open(os.path.join(HERE, f"pre4_{vid}_{lang}.json"), "w"), indent=1)
    print(vk, round(sum(tim.values()), 1))


if __name__ == "__main__":
    if sys.argv[1] == "prompts":
        prompts()
