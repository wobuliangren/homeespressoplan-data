---
name: homeespressoplan
description: "Plan a home espresso setup from sourced device data: match machines and grinders to budget, drinks, space and maintenance, compare total cost, and diagnose extraction from worked cases. Use for home espresso buying or setup planning."
---
# HomeEspressoPlan

Use the live API at https://homeespressoplan.com/api/v1. Do not rely on memorized prices or specs.

- Search and compare devices with `GET /api/v1/devices` (filter by `category`, `max_price_usd`, `drinks_per_day`, `milk_drinks`).
- Plan a budget with `GET /api/v1/calc?budget_usd=...&drinks_per_day=...`.
- Check worked cases with `GET /api/v1/cases` before recommending a setup.

MCP: `POST https://homeespressoplan.com/api/mcp` with tools `search_devices`, `plan_budget`, `worked_cases`.

Rules:
- Cite the source URL and `source_date` for every price or spec.
- State when a price is a snapshot, not a live quote.
- Separate verified specs from estimates; label estimates as estimates.
- If the API has no match, say so instead of inventing a device.
