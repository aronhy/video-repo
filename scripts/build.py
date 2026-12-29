#!/usr/bin/env python3
"""Regenerate image category pages and gallery data from data/image-styles.json."""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "data/image-styles.json").read_text())

for cat in data["categories"]:
    items = [s for s in data["styles"] if s["category"] == cat["id"]]
    lines = [f"# {cat['en']} · {cat['zh']}\n"]
    for s in items:
        lines.append(f"## {s['title']} · {s['title_zh']}\n")
        lines.append(
            f"- ID: `{s['id']}` · Status: {s['status']} · "
            f"Aspect: {s['params']['aspect_ratio']}\n"
        )
        if s.get("preview"):
            lines.append(f"![{s['title']}](../../../{s['preview']})\n")
        lines.append(f"```\n{s['prompt']}\n```\n")
        if s["variables"]:
            lines.append(f"Variables: {', '.join(s['variables'])}\n")
        for m in s.get("models_tested", []):
            lines.append(
                f"- ✅ Tested: {m['model']} via {m['platform']}, "
                f"{m['credits']} credits, {m['result']} ({m['date']})"
            )
        for p in s["pitfalls"]:
            lines.append(f"- ⚠️ {p}")
        lines.append(f"\nSource: {s['source']}\n")
    out = ROOT / "prompts/image" / cat["id"] / "README.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines))

shutil.copy(ROOT / "data/image-styles.json", ROOT / "site/image-styles.json")
print(f"built {len(data['categories'])} categories, {len(data['styles'])} styles")
