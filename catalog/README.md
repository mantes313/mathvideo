# Video katalogas botui

Kiekvienas sukurtas video čia turi įrašą, kad Mokinam botas galėtų rasti panašų uždavinį ir duoti nuorodą.

| Failas | Kas jame |
| --- | --- |
| `problems.json` | Uždaviniai: sąlyga, sprendimo žingsniai, taisyklė ir ar ji formulyne, spąstai, atsakymas, LT ir EN versijos |
| `posts.json` | Kur ir kada video išėjo (TikTok, Instagram, YouTube), su nuorodomis |
| `build.py` | Sujungia abu failus į `catalog.jsonl` |
| `catalog.jsonl` | Galutinis failas botui: vienas įrašas = vienas video vienos kalbos versija |
| `search_demo.py` | Paprasta paieškos demonstracija |

## Kaip botas naudoja katalogą

1. Iš `search_text` lauko kiekvienam įrašui padaro embedding'ą vietiniu modeliu (pvz. `bge-m3` per Ollama, supranta lietuviškai).
2. Mokinio klausimą paverčia embedding'u ir randa 1–3 artimiausius įrašus.
3. Mokinio režime pirmiausia duoda užuominą iš `why`, tada, jei reikia, `steps_latex` ir `answer`.
4. Pabaigoje pasiūlo video iš `links` (pirmenybė YouTube su laiku, tada TikTok ar Instagram).

Botas nesimoko iš video ir nėra permokomas: jis tik ieško kataloge, todėl cituoja tik patikrintus sprendimus. Naujas video bote atsiranda iškart, kai pridedamas jo įrašas.

## Naujas video

1. Pridėk įrašą į `problems.json` (tas pats formatas).
2. Kai video išeina, pridėk eilutę į `posts.json` su nuoroda.
3. `python3 catalog/build.py`, commit, push.
