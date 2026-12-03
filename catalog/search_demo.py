"""Paprasta paieškos demonstracija be jokių bibliotekų (žodžių persidengimas).
Tikrame bote vietoj to naudok embedding modelį (pvz. bge-m3 per Ollama), bet duomenys tie patys.
Paleisti: python3 catalog/search_demo.py "kaip rasti kiek kodų be pasikartojančių skaitmenų"
"""
import json, re, sys, unicodedata
from pathlib import Path

def words(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return {w[:5] for w in re.findall(r"[a-z0-9]+", s) if len(w) > 2}

q = words(" ".join(sys.argv[1:]) or "kiek partijų turnyre")
rows = [json.loads(l) for l in (Path(__file__).parent / "catalog.jsonl").open(encoding="utf-8")]
best = sorted(rows, key=lambda r: len(q & words(r["search_text"])), reverse=True)[:3]
for r in best:
    link = next((x["url"] for x in r["links"] if x["url"]), r["video_url"])
    print(f'{len(q & words(r["search_text"]))}  {r["uid"]:8} {r["title"]}  ->  {link}')
