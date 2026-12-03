"""Sugeneruoja lentos foną ir garso efektus (viskas savo, jokių autorių teisių problemų)."""
import os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
from scipy.ndimage import gaussian_filter
from PIL import Image

SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)


def save(name, x, peak=0.6):
    x = x / (np.max(np.abs(x)) + 1e-9) * peak
    wavfile.write(os.path.join(OUT, name), SR, (x * 32767).astype(np.int16))


def bp(x, lo, hi):
    return sosfilt(butter(4, [lo, hi], btype="band", fs=SR, output="sos"), x)


def chalk(dur):
    """Kreidos braukimas: atsitiktiniai brūkšniai su pauzėmis."""
    n = int(dur * SR)
    out = np.zeros(n)
    t = 0.0
    while t < dur - 0.05:
        L = rng.uniform(0.07, 0.22)
        a, b = int(t * SR), min(n, int((t + L) * SR))
        seg = rng.standard_normal(b - a)
        # „grubumas“: greitas amplitudės drebėjimas
        grit = 0.6 + 0.4 * np.abs(np.sin(np.linspace(0, rng.uniform(40, 90) * L * 6.28, b - a)))
        env = np.sin(np.linspace(0, np.pi, b - a)) ** 0.6
        out[a:b] += seg * grit * env * rng.uniform(0.6, 1.0)
        t += L + rng.uniform(0.02, 0.08)
    out = bp(out, 1800, 7000) + 0.25 * bp(out, 400, 1200)
    return out


def tick():
    t = np.arange(int(0.05 * SR)) / SR
    return np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 90) + 0.3 * rng.standard_normal(len(t)) * np.exp(-t * 300)


def ding():
    t = np.arange(int(1.2 * SR)) / SR
    x = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(880, 1), (1320, 0.5), (1760, 0.25), (2640, 0.12)])
    return x * np.exp(-t * 4) * np.minimum(1, t * 200)


def whoosh():
    n = int(0.55 * SR)
    x = rng.standard_normal(n)
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    lo = bp(x, 300, 1500) * env
    return lo


def pop():
    t = np.arange(int(0.12 * SR)) / SR
    f = 500 + 900 * t / t[-1]
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 30)


def board_bg(path):
    W, H = 1080, 1920
    base = np.array([28, 58, 46], float)  # tamsiai žalia lenta
    img = np.ones((H, W, 3)) * base
    smudge = gaussian_filter(rng.standard_normal((H, W)), 60) * 900
    fine = gaussian_filter(rng.standard_normal((H, W)), 1.2) * 6
    streaks = gaussian_filter(rng.standard_normal((H, W)), (3, 120)) * 160  # horizontalūs nutrynimo pėdsakai
    lum = smudge + fine + np.clip(streaks, 0, None)
    img += lum[..., None] * np.array([0.9, 1.0, 0.95])
    yy, xx = np.mgrid[0:H, 0:W]
    vign = 1 - 0.35 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 2
    img *= vign[..., None]
    # medinis rėmas
    fw = 26
    wood = np.array([110, 72, 40], float)
    grain = gaussian_filter(rng.standard_normal((H, W)), (0.8, 25)) * 120
    frame = np.zeros((H, W), bool)
    frame[:fw, :] = frame[-fw:, :] = frame[:, :fw] = frame[:, -fw:] = True
    woodimg = wood + grain[..., None] * np.array([1, 0.7, 0.45])
    img[frame] = woodimg[frame]
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path)


if __name__ == "__main__":
    board_bg(os.path.join(OUT, "board.png"))
    for d in [0.6, 0.8, 1.0, 1.2, 1.5, 2.0]:
        save(f"chalk_{d}.wav", chalk(d), 0.35)
    save("tick.wav", tick(), 0.5)
    save("ding.wav", ding(), 0.55)
    save("whoosh.wav", whoosh(), 0.35)
    save("pop.wav", pop(), 0.45)
    print("ok", os.listdir(OUT))
