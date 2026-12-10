"""Sumiksuoja su balsu, normalizuoja iki -14 LUFS, apkerpa iki 59.9 s ir PATIKRINA, kad kiekviename segmente girdisi balsas.
python3 finalize.py v5 lt out4/V5_lt.mp4 final4/5_bakterijos_lt.mp4"""
import json, subprocess, sys, os, re
import mix4, scripts4, scripts5
import scripts6, scripts7
mix4.VIDEOS = {**scripts4.VIDEOS, **scripts5.VIDEOS, **scripts6.VIDEOS, **scripts7.VIDEOS}
vid, lang, src, dst = sys.argv[1:5]
tmp = dst.replace(".mp4", "_mix.mp4"); nov = dst.replace(".mp4", "_novoice.mp4")
mix4.mix(vid, lang, src, tmp, True); mix4.mix(vid, lang, src, nov, True, stem=True)
dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",tmp],capture_output=True,text=True).stdout)
LN = "/home/claude/ext_skills/pkg/ffmpeg-skill/scripts/loudness.py"
tmp2 = dst.replace(".mp4", "_norm.mp4")
subprocess.run(["python3", LN, tmp, "-I", "-14", "--tp", "-1.5", "-o", tmp2, "--overwrite"], check=True, capture_output=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",tmp2,"-t",f"{min(dur,59.8):.2f}","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",dst],check=True)
def rms(f, a, b):
    o = subprocess.run(["ffmpeg","-nostats","-ss",f"{a:.2f}","-t",f"{b-a:.2f}","-i",f,"-vn","-af","highpass=f=250,lowpass=f=3500,volumedetect","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.search(r"mean_volume: ([-\d.]+)", o).group(1))
marks = json.load(open(f"marks4_{vid}_{lang}.json")); tim = json.load(open(f"timings4_{vid}_{lang}.json"))
bad = []
for k, m in marks.items():
    a, b = m + 0.3, m + 0.15 + tim[k] - 0.15
    if b - a < 0.3: continue
    v = rms(nov, a, b)   # nov = tik balso takelis toje pačioje vietoje kaip mikse
    if v < -45: bad.append(f"{k}({v:.0f}dB)")
    if os.environ.get("FZ_DEBUG"): print(k, round(a,1), round(b,1), v)
L = subprocess.run(["python3", LN, dst, "--measure"], capture_output=True, text=True)
I = re.search(r"(-?\d+\.\d+)\s*LUFS", L.stdout + L.stderr)
fd = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",dst],capture_output=True,text=True).stdout)
subprocess.run(["ffmpeg","-nostats","-i",dst,"-vn","-af","highpass=f=300,lowpass=f=3400,asetnsamples=48000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=/tmp/fz_rms.txt","-f","null","-"],capture_output=True)
lv=[float(x) for x in re.findall(r"RMS_level=([-\d.]+)",open("/tmp/fz_rms.txt").read())]
mx=max(lv); act=[x>mx-18 for x in lv]; run=best=0
for a in act: run=0 if a else run+1; best=max(best,run)
if best>3: bad.append(f"tyla {best}s")
for f in (tmp, tmp2, nov): os.remove(f)
print(f"{dst} dur={fd:.1f}s LUFS={I.group(1) if I else '?'} voice_segments={len(marks)-len(bad)}/{len(marks)} {'OK' if not bad and fd<=60 else 'PROBLEM ' + ' '.join(bad)}")
sys.exit(1 if bad or fd > 60 else 0)
