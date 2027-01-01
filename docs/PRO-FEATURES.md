# Working Pro features - `MAXXX-OS`

This repo now ships a **real, usable Pro toolset** in addition to the static site and checkout stub.
All tools are client-side, namespaced (`ubm-*` localStorage keys), and never touch the app's own data format.

## What works today
- **Export JSON / CSV** of the page's local app state (`monetization/pro-tools.js`): one free export per day, unlimited on Pro/Team.
- **Import / restore** a JSON backup (Pro/Team).
- **Save / apply / delete presets** of the current local state (saving is free, applying is Pro/Team).
- **Usage stats & daily limit counter** with transparent plan status.
- **License activation** using `MAXX-XXXXXXXX` keys, with a 7-day Pro trial and offline-friendly grace period.
- **Accessibility:** keyboard-focusable controls, ARIA dialog/status roles, Escape to close, reduced-motion rules.

## Pro features chosen for this repo
- Bring-your-own API key vault
- Priority model routing and usage caps
- Shared team agent seats
- Batch processing and scheduled reports

## Repo context
- Stack: Python (.md (27), .py (27), .jsonl (3), .gitignore (1), .json (1), .iss (1))
- Wired into top-level app HTML pages via two deferred local scripts (`app-banner.js`, `pro-tools.js`).
- Static front end: https://maxxx-os.pages.dev | Demo: https://maxxx-os.pages.dev/demo.html
- Logic library + unit-style self test: `monetization/pro-features.mjs`, `monetization/test-pro-features.mjs`

## Verify locally
```bash
node monetization/test-pro-features.mjs
node tests/smoke.mjs
```

## Upgrade path
Replace the placeholder license prefix `MAXX-` and checkout links in `monetization/config.json`
with your live Stripe/Lemon Squeezy URLs and Cloudflare Worker signed tokens. Support: ubada.devops@gmail.com.
