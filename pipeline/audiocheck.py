"""Tikrina, kad kiekvienas balso segmentas turi kalbos (ne tylą) ir trukmė prasminga."""
import json, subprocess, sys, glob, os
def mean_db(p):
    o=subprocess.run(['ffmpeg','-nostats','-i',p,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float([l for l in o.splitlines() if 'mean_volume' in l][0].split(':')[1].split()[0])
bad=0
for vk in sys.argv[1:]:
    vid,lang=vk.split('_'); t=json.load(open(f'timings4_{vid}_{lang}.json'))
    row=[]
    for k,d in t.items():
        p=f'voice4/{vk}/{k}.wav'; m=mean_db(p) if os.path.exists(p) else -99
        ok = m>-40 and d>0.4
        bad+= not ok; row.append(f"{k}:{d:.1f}s/{m:.0f}dB{'' if ok else ' !!!'}")
    print(vk,' | '.join(row))
sys.exit(1 if bad else 0)
