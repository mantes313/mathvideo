"""Anglų balsas be kreditų: Kokoro-82M (Apache-2.0), kiekvienas segmentas atskirai.
python3 kokoro_voice.py v4 en af_heart  -> voice4/v4_en/<key>.wav + timings4_v4_en.json"""
import json, os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kokoro_tts as _k; sys.modules["tts"] = _k
from tts import say
HERE = os.path.dirname(os.path.abspath(__file__))

def run(vid, lang, voice, speed=1.0, module="scripts4"):
    VIDEOS = importlib.import_module(module).VIDEOS
    d = os.path.join(HERE, "voice4", f"{vid}_{lang}"); os.makedirs(d, exist_ok=True)
    tim = {}
    for s in VIDEOS[vid]:
        dur, _ = say(s[lang], os.path.join(d, f"{s['key']}.wav"), voice, speed)
        tim[s["key"]] = round(dur, 3)
    json.dump(tim, open(os.path.join(HERE, f"timings4_{vid}_{lang}.json"), "w"), indent=1)
    json.dump({k: 0.0 for k in tim}, open(os.path.join(HERE, f"pre4_{vid}_{lang}.json"), "w"))
    print(vid, lang, voice, round(sum(tim.values()), 1), "s")

if __name__ == "__main__":
    a = sys.argv[1:]
    run(a[0], a[1], a[2] if len(a) > 2 else "af_heart", float(a[3]) if len(a) > 3 else 1.0, a[4] if len(a) > 4 else "scripts4")
