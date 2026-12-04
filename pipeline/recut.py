import json, os, re, subprocess, sys
import voice4, scripts4
voice4.VIDEOS = {**scripts4.VIDEOS, **getattr(voice4, "VIDEOS", {})}
RAW = voice4.RAW
def sil_bounds(vk, n):
    o = subprocess.run(["ffmpeg","-nostats","-i",os.path.join(RAW,f"{vk}.mp3"),"-af","silencedetect=n=-40dB:d=0.25","-f","null","-"],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",o)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",o)]
    dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",os.path.join(RAW,f"{vk}.mp3")],capture_output=True,text=True).stdout)
    gaps=[(e-s,s,e) for s,e in zip(st,en) if s>0.05 and e<dur-0.05]
    lead = en[0] if st and st[0] < 0.05 else 0.0
    tail = st[-1] if len(st)>len(en) else dur
    big=sorted(sorted(gaps,reverse=True)[:n-1],key=lambda g:g[1])
    assert len(big)==n-1,(vk,len(gaps))
    pts=[lead]+[x for g in big for x in (g[1],g[2])]+[tail]
    return [(pts[2*i],pts[2*i+1]) for i in range(n)], [round(g[0],2) for g in big]
for vk in sys.argv[1:]:
    vid,lang=vk.split("_"); n=len(voice4.VIDEOS[vid])
    wj=os.path.join(RAW,f"{vk}_words.json")
    if os.path.exists(wj):
        b=voice4.bounds(json.load(open(wj))["words"]); src="words"
        if len(b)!=n: b,g=sil_bounds(vk,n); src="silence"
    else:
        b,g=sil_bounds(vk,n); src=f"silence gaps {min(g)}..{max(g)}"
    voice4.cut(vk,b); print(vk,src)
