"""Sujungia problems.json ir posts.json į catalog.jsonl: vienas įrašas = vienas video vienos kalbos versija.

Botas ima catalog.jsonl, iš lauko `search_text` daro embedding'us ir ieško panašiausio uždavinio.
Paleisti: python3 catalog/build.py
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
RAW = "https://raw.githubusercontent.com/mantes313/mathvideo/main/"

problems = json.loads((HERE / "problems.json").read_text(encoding="utf-8"))
posts = json.loads((HERE / "posts.json").read_text(encoding="utf-8"))

out = []
for p in problems:
    for lang in ("lt", "en"):
        v = p[lang]
        file_ok = (HERE.parent / v["video_file"]).exists()
        links = [
            {k: x[k] for k in ("platform", "account", "at", "url")}
            for x in posts
            if x["id"] == p["id"] and x["lang"] == lang
        ]
        topic = p["topic"] if lang == "lt" else p["topic_en"]
        search_text = " | ".join(
            s for s in [v["title"], topic, v["problem"], v["why"], v.get("trap") or "", v["rule"], " ".join(p["tags"])] if s
        )
        out.append({
            "uid": f'{p["id"]}_{lang}',
            "id": p["id"],
            "lang": lang,
            "topic": topic,
            "source": p["source"] if lang == "lt" else None,
            "title": v["title"],
            "problem": v["problem"],
            "problem_latex": p["problem_latex"],
            "why": v["why"],
            "trap": v.get("trap"),
            "rule": v["rule"],
            "rules_latex": p["rules"],
            "steps_latex": p["steps_latex"],
            "answer": p["answer"],
            "answer_latex": p["answer_latex"],
            "video_url": RAW + v["video_file"] if file_ok else None,
            "duration_s": v["duration_s"],
            "links": links,
            "search_text": search_text,
        })

with open(HERE / "catalog.jsonl", "w", encoding="utf-8") as f:
    for r in out:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"{len(out)} įrašai -> catalog.jsonl")
