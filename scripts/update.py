#!/usr/bin/env python3
"""Refresh data/devices.json and data/cases.json from the live API.

Only the public read-only endpoints are called; no key is required.
Counts and the data date in data/manifest.json are rewritten from what
the API actually returned. Page records are maintained from the site
sitemap by the dataset build, not by this script.
"""
import json, os, urllib.request

DOMAIN = "homeespressoplan.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get(path):
    req = urllib.request.Request("https://" + DOMAIN + path,
                                 headers={"accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def main():
    devices = get("/api/v1/devices")
    cases = get("/api/v1/cases")
    for name, payload in (("devices", devices), ("cases", cases)):
        with open(os.path.join(ROOT, "data", name + ".json"), "w") as f:
            json.dump(payload, f, indent=1, ensure_ascii=False)
    manifest_path = os.path.join(ROOT, "data", "manifest.json")
    manifest = json.load(open(manifest_path)) if os.path.exists(manifest_path) else {}
    manifest["data_updated"] = devices.get("data_updated")
    manifest.setdefault("records", {})["devices"] = len(devices.get("devices", []))
    manifest["records"]["cases"] = len(cases.get("cases", []))
    manifest["records"]["total"] = sum(
        manifest["records"].get(k, 0) for k in ("devices", "cases", "pages"))
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
    print(manifest["records"], manifest["data_updated"])


if __name__ == "__main__":
    main()
