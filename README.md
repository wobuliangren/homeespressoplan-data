# homeespressoplan-data

Open dataset & agent skill for [homeespressoplan.com](https://homeespressoplan.com) — home espresso setup planning. CC BY 4.0.

## Contents

- `SKILL.md` — agent skill, mirrored from https://homeespressoplan.com/SKILL.md
- `data/devices.json` — snapshot of `GET /api/v1/devices`
- `data/cases.json` — snapshot of `GET /api/v1/cases`
- `data/manifest.json` — dataset manifest with live API endpoints
- `scripts/update.py` — refresh the snapshots from the live API (run weekly by GitHub Actions)

## Dataset (live API, free, no key)

- Devices: https://homeespressoplan.com/api/v1/devices
- Worked cases (8): https://homeespressoplan.com/api/v1/cases
- All-in cost calculator: https://homeespressoplan.com/api/v1/calc?machine_usd=700&grinder_usd=200&accessories_usd=100&beans_kg_month=1&bean_price_per_kg_usd=40&years=3
- OpenAPI: https://homeespressoplan.com/api/v1/openapi.json
- MCP: POST https://homeespressoplan.com/api/mcp

Prices are dated references, not live quotes; cite each record's `source_date`.

## License

CC BY 4.0. Cite HomeEspressoPlan (homeespressoplan.com).
