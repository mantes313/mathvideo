"""Baltos lentos fonas, markerio garsai ir savo sukurta lo-fi muzika (be autorių teisių problemų)."""
import os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
from scipy.ndimage import gaussian_filter
from PIL import Image

SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
rng = np.random.default_rng(11)


def save(name, x, peak):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    if x.ndim == 1:
        wavfile.write(os.path.join(OUT, name), SR, (x * 32767).astype(np.int16))
    else:
        wavfile.write(os.path.join(OUT, name), SR, (x.T * 32767).astype(np.int16))


def filt(x, lo=None, hi=None, order=4):
    if lo and hi:
        sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    elif hi:
        sos = butter(order, hi, btype="low", fs=SR, output="sos")
    else:
        sos = butter(order, lo, btype="high", fs=SR, output="sos")
    return sosfilt(sos, x)


def whiteboard(path):
    W, H = 1080, 1920
    img = np.ones((H, W, 3)) * np.array([246, 246, 243], float)
    ghost = gaussian_filter(rng.standard_normal((H, W)), 50) * 260      # seni nutrinti užrašai
    streak = gaussian_filter(rng.standard_normal((H, W)), (4, 140)) * 140
    fine = gaussian_filter(rng.standard_normal((H, W)), 1.0) * 2.0
    lum = -np.abs(ghost) * 0.9 - np.abs(streak) * 0.7 + fine
    img += lum[..., None] * np.array([1, 1, 1.02])
    yy, xx = np.mgrid[0:H, 0:W]
    glare = np.exp(-(((xx - W * 0.72) / 420) ** 2 + ((yy - H * 0.22) / 520) ** 2)) * 7   # šviesos atspindys
    img += glare[..., None]
    vign = 1 - 0.10 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    img *= vign[..., None]
    fw = 22   # aliuminio rėmas
    t = np.linspace(0, 1, fw)
    metal = (170 + 60 * np.sin(t * np.pi))[:, None]
    for i in range(fw):
        c = np.array([metal[i, 0]] * 3) * np.array([0.97, 0.98, 1.0])
        img[i, :] = c; img[H - 1 - i, :] = c; img[:, i] = c; img[:, W - 1 - i] = c
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path)


def marker(dur):
    n = int(dur * SR); out = np.zeros(n); t = 0.0
    while t < dur - 0.04:
        L = rng.uniform(0.06, 0.18)
        a, b = int(t * SR), min(n, int((t + L) * SR))
        seg = rng.standard_normal(b - a)
        env = np.sin(np.linspace(0, np.pi, b - a)) ** 0.8
        out[a:b] += seg * env * rng.uniform(0.5, 1.0)
        t += L + rng.uniform(0.02, 0.07)
    return filt(out, 900, 3800) + 0.15 * filt(out, 3800, 8000)


def tick():
    t = np.arange(int(0.05 * SR)) / SR
    return np.sin(2 * np.pi * 1400 * t) * np.exp(-t * 90)


def ding():
    t = np.arange(int(1.2 * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(988, 1), (1482, 0.5), (1976, 0.25)])
    return x * np.exp(-t * 4) * np.minimum(1, t * 200)


def whoosh():
    n = int(0.5 * SR)
    return filt(rng.standard_normal(n), 300, 1800) * np.sin(np.linspace(0, np.pi, n)) ** 2


def pop():
    t = np.arange(int(0.12 * SR)) / SR
    f = 500 + 900 * t / t[-1]
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30)


def note_freq(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def epiano(m, dur, vel=1.0):
    t = np.arange(int(dur * SR)) / SR
    f = note_freq(m)
    x = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t + 0.3) + 0.08 * np.sin(2 * np.pi * 3 * f * t))
    x *= np.exp(-t * 1.6) * (1 + 0.12 * np.sin(2 * np.pi * 4.5 * t))     # trem
    return x * vel * np.minimum(1, t * 120)


def lofi(seconds=75, bpm=78):
    beat = 60 / bpm
    n = int(seconds * SR)
    mix = np.zeros(n)
    # Fmaj7 – Em7 – Dm7 – Cmaj7 (po 1 taktą = 4 dūžiai)
    chords = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]
    bar = 4 * beat
    k = 0; t0 = 0.0
    while t0 < seconds:
        ch = chords[k % 4]
        for j, m in enumerate(ch):
            s = epiano(m + 12, bar * 1.05, 0.5)
            a = int((t0 + j * 0.012) * SR); b = min(n, a + len(s))
            mix[a:b] += s[: b - a]
        # bosas
        bs = epiano(ch[0] - 12, bar * 0.9, 0.7)
        a = int(t0 * SR); b = min(n, a + len(bs)); mix[a:b] += bs[: b - a] * 0.8
        t0 += bar; k += 1
    # būgnai
    drums = np.zeros(n)
    kt = np.arange(int(0.25 * SR)) / SR
    kick = np.sin(2 * np.pi * (50 + 60 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 12)
    hat = filt(rng.standard_normal(int(0.05 * SR)), lo=6000) * np.exp(-np.arange(int(0.05 * SR)) / SR * 80)
    snare = filt(rng.standard_normal(int(0.18 * SR)), 1200, 6000) * np.exp(-np.arange(int(0.18 * SR)) / SR * 22)
    i = 0; tb = 0.0
    while tb < seconds - 0.3:
        a = int(tb * SR)
        if i % 4 in (0, 2):
            drums[a:a + len(kick)] += kick[: max(0, min(len(kick), n - a))] * 0.9
        if i % 4 in (1, 3):
            drums[a:a + len(snare)] += snare[: max(0, min(len(snare), n - a))] * 0.35
        for off in (0, beat / 2 + 0.03):   # „swing“ hi-hat
            a2 = int((tb + off) * SR)
            if a2 + len(hat) < n:
                drums[a2:a2 + len(hat)] += hat * 0.18
        tb += beat; i += 1
    crackle = np.zeros(n)
    idx = rng.integers(0, n, size=int(seconds * 25))
    crackle[idx] = rng.uniform(-1, 1, size=len(idx))
    crackle = filt(crackle, 1000, 9000) * 0.25 + filt(rng.standard_normal(n), lo=2000) * 0.004
    music = filt(mix, hi=2800) * 0.55 + drums * 0.6 + crackle
    fade = np.ones(n); f = int(1.5 * SR); fade[:f] = np.linspace(0, 1, f); fade[-f:] = np.linspace(1, 0, f)
    return music * fade


if __name__ == "__main__":
    whiteboard(os.path.join(OUT, "whiteboard.png"))
    for d in [0.4, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0]:
        save(f"marker_{d}.wav", marker(d), 0.22)
    save("wb_tick.wav", tick(), 0.45)
    save("wb_ding.wav", ding(), 0.5)
    save("wb_whoosh.wav", whoosh(), 0.3)
    save("wb_pop.wav", pop(), 0.4)
    save("lofi.wav", lofi(), 0.8)
    print("ok")
