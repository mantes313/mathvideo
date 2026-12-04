"""Antras savas muzikos takelis: šviesesnis „study pop“ su marimba arpeggio (96 bpm, Am–F–C–G)."""
import numpy as np
from assets2 import SR, save, filt, note_freq, rng

def marimba(m, dur, vel=1.0):
    t = np.arange(int(dur * SR)) / SR; f = note_freq(m)
    x = np.sin(2*np.pi*f*t)*np.exp(-t*5) + 0.25*np.sin(2*np.pi*4*f*t)*np.exp(-t*18) + 0.1*np.sin(2*np.pi*10*f*t)*np.exp(-t*40)
    return x * vel * np.minimum(1, t*400)

def pad(ms, dur):
    t = np.arange(int(dur * SR)) / SR
    x = sum(np.sin(2*np.pi*note_freq(m)*t) + 0.4*np.sin(2*np.pi*note_freq(m)*1.005*t) for m in ms)
    env = np.minimum(1, t/0.4) * np.minimum(1, (dur - t)/0.4)
    return filt(x * env, hi=1500) * 0.08

def track(seconds=75, bpm=96):
    beat = 60/bpm; bar = 4*beat; n = int(seconds*SR); mix = np.zeros(n)
    chords = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 52, 55, 60], [55, 59, 62, 67]]   # Am F C G
    pattern = [0, 1, 2, 3, 2, 1, 2, 3]
    t0, k = 0.0, 0
    def add(sig, t, g=1.0):
        a = int(t*SR); b = min(n, a+len(sig))
        if a < n: mix[a:b] += sig[:b-a]*g
    while t0 < seconds:
        ch = chords[k % 4]
        for i, p in enumerate(pattern):
            add(marimba(ch[p] + 12, beat*1.2, 0.55 if i % 2 == 0 else 0.4), t0 + i*beat/2)
        add(pad(ch, bar*1.02), t0, 1.0)
        bt = np.arange(int(bar*0.95*SR))/SR
        bass = np.sin(2*np.pi*note_freq(ch[0]-24)*bt)*np.exp(-bt*1.2)*np.minimum(1, bt*200)
        add(bass, t0, 0.55)
        t0 += bar; k += 1
    drums = np.zeros(n)
    kt = np.arange(int(0.2*SR))/SR
    kick = np.sin(2*np.pi*(55+70*np.exp(-kt*35))*kt)*np.exp(-kt*14)
    clap = filt(rng.standard_normal(int(0.12*SR)), 900, 5000)*np.exp(-np.arange(int(0.12*SR))/SR*30)
    shk = filt(rng.standard_normal(int(0.03*SR)), lo=7000)*np.exp(-np.arange(int(0.03*SR))/SR*120)
    tb, i = 0.0, 0
    while tb < seconds-0.3:
        a = int(tb*SR)
        if i % 4 in (0, 2): drums[a:a+len(kick)] += kick[:max(0, min(len(kick), n-a))]*0.7
        if i % 4 in (1, 3): drums[a:a+len(clap)] += clap[:max(0, min(len(clap), n-a))]*0.25
        for q in range(4):
            a2 = int((tb + q*beat/4)*SR)
            if a2+len(shk) < n: drums[a2:a2+len(shk)] += shk*(0.12 if q % 2 else 0.06)
        tb += beat; i += 1
    music = filt(mix, hi=5000)*0.6 + drums*0.55
    fade = np.ones(n); f = int(1.5*SR); fade[:f] = np.linspace(0, 1, f); fade[-f:] = np.linspace(1, 0, f)
    return music*fade

if __name__ == "__main__":
    save("study_pluck.wav", track(), 0.8)
    print("ok")
