import json, pathlib, re, sys
root=pathlib.Path(__file__).resolve().parents[1]
data=json.loads((root/"catalog/catalog.json").read_text())
entries=data["entries"]; errors=[]
names=[e["name"] for e in entries]
if len(names)!=len(set(names)): errors.append("duplicate names")
for e in entries:
    for f in ["name","set","category","purpose","when_to_use","integration_status","safety","snapshot_date","license"]:
        if not e.get(f): errors.append(f"{e.get('name')} missing {f}")
    if e.get("verified"):
        if not re.match(r"https://github\.com/[^/]+/[^/]+$", e.get("url") or ""): errors.append(f"{e['name']} bad url")
    elif e.get("url"): errors.append(f"{e['name']} unverified with url")
for p in root.rglob("*"):
    if p.is_file() and p.suffix in {".md",".json",".py"}:
        t=p.read_text(errors="ignore")
        if "\u2014" in t or "\u2013" in t: errors.append(f"dash found in {p}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"catalog ok: {len(entries)} entries")
