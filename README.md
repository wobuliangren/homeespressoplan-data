# homeespressoplan-data

Open dataset & agent skill for [homeespressoplan.com](https://homeespressoplan.com/) — home espresso setup planning: equipment dimensions, cabinet fit, 54mm/58mm compatibility, budget allocation worked cases and published guides. CC BY 4.0.

## Contents

- `SKILL.md` — agent skill (usage and interface pointers only; same text as https://homeespressoplan.com/SKILL.md at version 2026-12-31)
- `data/devices.json` — 16 equipment records (snapshot; live: `GET /api/v1/devices`)
- `data/cases.json` — 3 verified worked cases (snapshot; live: `GET /api/v1/cases`)
- `data/pages.json` — 24 published page records from the site sitemap
- `data/manifest.json` — version, record counts, data date and live API endpoints
- `scripts/update.py` — refresh the device/case snapshots from the live API

## Dataset (live API, free, no key required)

- Version 2026-12-31; equipment/case data date 2026-12-24; 43 records in total
- Devices (16): https://homeespressoplan.com/api/v1/devices
- Worked cases (3): https://homeespressoplan.com/api/v1/cases
- Calculator tool `plan_budget`: https://homeespressoplan.com/api/v1/calc (see https://homeespressoplan.com/api/v1 for the current parameter schema)
- OpenAPI: https://homeespressoplan.com/api/v1/openapi.json
- MCP: POST https://homeespressoplan.com/api/mcp

Prices are dated reference prices from named sources, not live retailer prices; cite each record's `url` and `source_date`/`data_updated`. Missing or null fields are unknown, never zero.

## License

CC BY 4.0. Attribute HomeEspressoPlan with a link to https://homeespressoplan.com/ in every use.
