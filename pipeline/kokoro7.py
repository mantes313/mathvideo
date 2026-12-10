"""Kokoro balsas su balsu kiekvienam segmentui (seg['voice'] arba numatytas)."""
import json, os, sys
sys.path.insert(0, "/home/claude/kokoro")
from tts import say
import scripts7
HERE = os.path.dirname(os.path.abspath(__file__))
def run(vid, voice, speed=1.0, lang="en"):
    d = os.path.join(HERE, "voice4", f"{vid}_{lang}"); os.makedirs(d, exist_ok=True)
    tim = {}
    for s in scripts7.VIDEOS[vid]:
        dur, _ = say(s[lang], os.path.join(d, f"{s['key']}.wav"), s.get("voice", voice), speed)
        tim[s["key"]] = round(dur, 3)
    json.dump(tim, open(os.path.join(HERE, f"timings4_{vid}_{lang}.json"), "w"), indent=1)
    json.dump({k: 0.0 for k in tim}, open(os.path.join(HERE, f"pre4_{vid}_{lang}.json"), "w"))
    print(vid, round(sum(tim.values()), 1), "s", tim)
if __name__ == "__main__":
    a = sys.argv[1:]
    run(a[0], a[1] if len(a) > 1 else "am_michael", float(a[2]) if len(a) > 2 else 1.0)
