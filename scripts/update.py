"""Refresh dataset snapshots from the official HomeEspressoPlan API."""
import json
import pathlib
import urllib.request

BASE = "https://homeespressoplan.com/api/v1"
OUT = pathlib.Path(__file__).resolve().parent.parent / "data"

for name in ("devices", "cases"):
    req = urllib.request.Request(f"{BASE}/{name}", headers={"User-Agent": "homeespressoplan-data updater"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    OUT.mkdir(exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
    print(name, len(payload.get(name, [])))
