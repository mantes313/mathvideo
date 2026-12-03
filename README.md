# mathvideo

Math Shorts kanalų (LT VBE ir EN mokomasis) video gamyba: animacijos per kodą (Manim), balsas per ElevenLabs, įkėlimas per Buffer (TikTok) ir Metricool (Instagram).

## Struktūra

- `videos/` – galutiniai mp4 failai. Buffer ir Metricool juos ima per `raw.githubusercontent.com` nuorodas.
- `pipeline/` – visas kodas ir failai, iš kurių video gaminami.

| Failas | Kas tai |
| --- | --- |
| `pipeline/scripts3.py`, `scripts4.py` | Įgarsinimo tekstai (LT ir EN), segmentas = viena pastraipa |
| `pipeline/board.py`, `shorts3.py` | 1–3 video: žalia kreidos lenta |
| `pipeline/wb.py`, `shorts4.py` | 4+ video: balta lenta, markeris arba ranka (`WB_TOOL=marker` / `hand`) |
| `pipeline/assets.py`, `assets2.py` | Generuoja fonus, garso efektus ir lo-fi muziką |
| `pipeline/voice.py`, `voice4.py` | Balso karpymas pagal pauzes ir žodžių laikus, maišymas |
| `pipeline/mix4.py` | Galutinis garsas: efektai + muzika + balsas |
| `pipeline/r3.sh`, `r4.sh` | Video renderinimas: `./r4.sh V4 lt` |

## Kaip pasigaminti video

```bash
cd pipeline
bash setup.sh                      # vieną kartą: ffmpeg, LaTeX, Manim, šriftai
python3 assets2.py                 # vieną kartą: fonas, garsai, muzika (jau įkelti į assets/)
./r4.sh V4 lt                      # renderina video be balso -> out4/V4_lt.mp4
python3 mix4.py v4 lt out4/V4_lt.mp4 final4/4_sachmatai_lt.mp4            # be balso
python3 mix4.py v4 lt out4/V4_lt.mp4 final4/4_sachmatai_lt.mp4 --voice    # su balsu
```

Su balsu: sugeneruok įgarsinimą iš `voice_raw4/prompt_<video>_<kalba>.txt` (ElevenLabs eleven_v4, LT balsas „Paulius“, EN „Liam“), supjaustyk su `voice4.py`, tada `./r4.sh` dar kartą – animacija prisitaiko prie balso trukmės.

## Taisyklės

- Įgarsinimo tekste nenaudoti dvitaškių, brūkšnių ir kabliataškių – balsas juos skaito kaip žodžius.
- Uždaviniai – tik VBE A kursas (sunkesni), kol komentaruose nebus noro B kurso.
- TikTok ir Instagram įrašai žymimi kaip AI turinys.

## Licencijos

- Šriftai: Caveat ir Fira Sans (SIL OFL 1.1), Permanent Marker (Apache 2.0).
- Rankos paveikslėlis: Google Noto Emoji (Apache 2.0), žr. `pipeline/assets/hand/LICENSE-noto-emoji-apache2.txt`.
- Muzika, garso efektai ir fonai sugeneruoti kodu (`assets.py`, `assets2.py`).

## Katalogas botui

`catalog/` saugo kiekvieno video uždavinį, sprendimą ir nuorodas. Mokinam botas jame ieško panašių uždavinių. Žr. `catalog/README.md`.
