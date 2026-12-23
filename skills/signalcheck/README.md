# SignalCheck

Check your tags. Find the problem. Check the fix.

SignalCheck helps your AI assistant check website tags and events across GTM, GA4, Meta, Google Ads, TikTok, Snapchat and other tools. Find missing or repeated events, wrong destinations and incomplete shopping data, then investigate and retest fixes against the original checks.

Start with the tools you use and the customer action you want to measure: a page view, product view, click or form submission. The assistant discovers what is installed, asks what else belongs in the check, and helps define what should happen. Reports separate observed failures, suspected causes and untested outcomes.

## Use the skill

Give your assistant [SKILL.md](SKILL.md) and access to this folder. Ask:

> Use SignalCheck on my most important customer journey at https://example.com. Discover the tags and events, help define the intended result, run the available browser checks, and show the evidence and next action. Prepare fixes within my authorized scope and retest applied changes against the original checks.

The skill includes guided setup, tracking and consent audits, form checks, repair verification, traffic analysis, reports, and scheduling instructions. Your assistant supplies connected tools, permissions, browser access and any scheduler. Installing the skill does not enable monitoring.

## Run the included browser tools

The complete portable runtime is included at `scripts/browser-qa/`. From the CMO repository root:

```sh
cd skills/signalcheck/scripts/browser-qa
npm ci --ignore-scripts --no-audit --no-fund
npx playwright install chromium
```

Requires Node 22 or newer and Chromium's system dependencies. On Linux, use `npx playwright install --with-deps chromium` when needed.

Copy `config/example.json` to a private site profile, replace the example URL and intended destinations, and configure the expected actions and consent behavior. Then run:

```sh
node bin/run.mjs --config /absolute/path/site.json --output /absolute/path/qa/current
node bin/report.mjs /absolute/path/qa/current/report.json
```

Keep site profiles, credentials, customer data and generated evidence outside this public repository. Default runs do not fill or submit forms; page loads can still create analytics traffic. Successful submissions require explicit authorization, QA routing and the skill's configured checks. The bundled runner does not execute purchases.

## What a result establishes

Browser evidence can show requests and decoded events for the routes, actions, devices and consent states actually tested. An installed script does not prove an event fired. A browser request does not prove a vendor counted a conversion or a CRM received a lead. Backend/platform checks require separate authorized access; missing evidence stays untested.

Use the linked references in [SKILL.md](SKILL.md) for setup, supported checks, audit modules, reports, updates and recurring reviews.

## Source and updates

This is a pinned copy of the portable SignalCheck skill, with its MIT license and upstream runtime/tests preserved. It does not automatically track upstream changes. See [UPSTREAM.md](UPSTREAM.md) for the imported revision.

For the standalone cross-platform installer, plugin packaging, CI scheduling template and full distribution documentation:

https://github.com/russpage/signalcheck

Created by Russ Page. [MIT license](LICENSE).
