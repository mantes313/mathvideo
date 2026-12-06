"""Atnaujinta versija pakartotiniam kėlimui: kita muzika + didelis kabliukas pirmas 2,5 s. Balsas nekeičiamas."""
import subprocess, sys, os
JOBS = [
 ("v4","lt","V4","4_sachmatai","552? NE!"), ("v5","lt","V5","5_bakterijos","TAŠKO NEGAUSI!"), ("v6","lt","V6","6_piramide","PASLĖPTAS TRIKAMPIS"),
 ("v7","lt","V7","7_klaida","0 TAŠKŲ?!"), ("v8","lt","V8","8_saknis","LOGIŠKA, BET NE"), ("v9","lt","V9","9_sritis","VIENAS NETINKA!"), ("v10","lt","V10","10_sinusas","ŽENKLAS!"),
 ("v4","en","V4","4_sachmatai","552? NO!"), ("v5","en","V5","5_bakterijos","NO POINTS!"), ("v6","en","V6","6_piramide","HIDDEN TRIANGLE"),
 ("v7","en","V7","7_klaida","ZERO POINTS?!"), ("v8","en","V8","8_saknis","LOGICAL, BUT NO"), ("v9","en","V9","9_sritis","ONE ROOT IS FAKE!"), ("v10","en","V10","10_sinusas","WRONG SIGN!"),
]
FONT = "/root/.fonts/PermanentMarker-Regular.ttf"
FONT_LT = "/root/.fonts/Caveat.ttf"
env = dict(os.environ, MUSIC="lofi.wav")
for vid, lang, V, name, hook in JOBS:
    if len(sys.argv) > 1 and f"{vid}_{lang}" not in sys.argv[1:]: continue
    tmp = f"final6/{name}_{lang}_tmp.mp4"; out = f"final6/{name}_{lang}_r.mp4"
    r = subprocess.run(["python3", "finalize.py", vid, lang, f"out4/{V}_{lang}.mp4", tmp], capture_output=True, text=True, env=env)
    line = (r.stdout + r.stderr).strip().splitlines()[-1]
    txt = hook.replace(":", r"\:").replace("'", r"\'")
    vf = (f"drawtext=fontfile={FONT_LT if lang == 'lt' else FONT}:text='{txt}':fontsize={min(150, int(1900/len(hook))) if lang == 'lt' else 118}:fontcolor=#D7263D:borderw=10:bordercolor=white:"
          f"x=(w-text_w)/2:y=h*0.70:enable='lt(t,2.6)':alpha='if(lt(t,2.2),1,(2.6-t)/0.4)'")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-c:a", "copy", out], check=True)
    os.remove(tmp)
    d = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout.strip()
    print(name, lang, d, "|", line.split(" ", 1)[1] if " " in line else line, flush=True)
