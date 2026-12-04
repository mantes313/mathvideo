"""Nemokamas anglų balsas su Kokoro-82M (Apache-2.0). Kiekvienas segmentas generuojamas atskirai, todėl karpyti nereikia."""
import sys, time, soundfile as sf
from kokoro_onnx import Kokoro
K = Kokoro("/home/claude/kokoro/kokoro-v1.0.onnx", "/home/claude/kokoro/voices-v1.0.bin")
def say(text, out, voice="am_michael", speed=1.0):
    t = time.time()
    a, sr = K.create(text, voice=voice, speed=speed, lang="en-us")
    sf.write(out, a, sr)
    return len(a) / sr, time.time() - t
if __name__ == "__main__":
    print([v for v in K.get_voices()][:60])
