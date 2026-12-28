# homeespressoplan-data

Open dataset & agent skill for [homeespressoplan.com](https://homeespressoplan.com) — home espresso setup planning and extraction diagnosis. CC BY 4.0.

## Contents

- `SKILL.md` — agent skill, mirrored from https://homeespressoplan.com/SKILL.md
- `data/devices.json` — snapshot of `GET /api/v1/devices`
- `data/cases.json` — snapshot of `GET /api/v1/cases`
- `data/manifest.json` — dataset manifest with live API endpoints
- `scripts/update.py` — refresh the snapshots from the live API (run weekly by GitHub Actions)

## Dataset (live API, free, no key)

- Devices: https://homeespressoplan.com/api/v1/devices
- Worked cases: https://homeespressoplan.com/api/v1/cases
- Budget calculator: https://homeespressoplan.com/api/v1/calc?budget_usd=900&drinks_per_day=2
- API index: https://homeespressoplan.com/api/v1
- MCP: POST https://homeespressoplan.com/api/mcp

Prices are dated snapshots, not live quotes; cite each record's `source_date`.

## License

CC BY 4.0. Cite HomeEspressoPlan (homeespressoplan.com).
