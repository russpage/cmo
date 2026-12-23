# CMO description review

Date: 2026-12-23. Product source: https://github.com/russpage/signalcheck/tree/91d59d437326e7b6968fbe62c529c7220194b04a/skills/signalcheck

## Exact scope

Evaluate the SignalCheck catalogue row in the CMO root README and the complete `skills/signalcheck/README.md` shipped with this import. Preserve upstream SKILL.md and runtime wording unchanged. Audience: marketers and their AI assistants choosing a CMO workflow. Role: utility directory and setup documentation, not a claim of exclusive advantage.

Catalogue wording:

> Check GTM, GA4, Meta, Google Ads and other website tags and events; investigate failures and retest fixes.

The local README retains “Check your tags. Find the problem. Check the fix.” and names GTM, GA4, Meta, Google Ads, TikTok and Snapchat. It explains discovery, intended actions, reporting, runtime setup, permissions and limits before linking the complete skill and upstream distribution.

## Canonical 12 tests

| Test | Status | Concrete reason and review basis |
| --- | --- | --- |
| Pointing | Pass | SKILL.md, tag-events/tag-requests modules, action ledger and reporting implement the stated tracking and retest work. |
| Visual | Pass | The visible copy names a page view, product view, click and form submission, followed by reports and a retest. |
| Falsifiable | Pass | A configured missing/repeated event, wrong destination or unchanged-contract repair can be checked against fixture output. Final vendor receipt is explicitly excluded from browser-only proof. |
| Ownable | Pass | Utility-role description of this supplied package; no exclusive mechanism or competitive advantage is asserted. |
| Two-second | Pass | Editorial inference: “check website tracking and investigate what failed.” The named tracking tools orient the intended marketing reader immediately. No timed audience test was conducted. |
| Promise | Pass | The copy offers a tracking check, evidence and a next action, with fixes retested against the original expectations. |
| Delivery | Pass | README support explains discovery and reporting, gives a runnable command and links the full workflow and limits. |
| Evidence | Pass | The portable source includes the named workflows, request decoders, generic request rules, commerce checks and action verification. Host tools/access are stated requirements; no claim of counted sales or automatic hosting is made. |
| Competitor | Pass | Directory/setup utility role only. Manual browser inspection is a plausible alternative; shared category language is used for identification, not differentiation. No competitor superiority or uniqueness claim is made or inferred. |
| Voice | Pass | Editorial judgment against the existing CMO and upstream language: direct verbs, familiar tool names and explicit next steps; no invented customer testimony or inflated benefit claim. |
| Action | Pass | Give the assistant SKILL.md and a site/customer action, or install the included runtime. The standalone installer is linked separately so CMO paths are not confused with root-level upstream scripts. |
| Read-aloud | Pass | Written spoken-flow review of the exact row and README: short governing sentences, concrete examples and separately presented commands avoid an overloaded setup paragraph. No human/audio test is claimed. |

First mandatory failure: none in this scoped editorial review. Adversarial check: “Check the fix” could imply a business outcome; the README explicitly limits browser results and requires separate evidence for vendor counting and CRM receipt. Scheduling instructions are not represented as an enabled schedule. TikTok/Snapchat coverage is qualified by SKILL.md's generic request contracts; universal decoding is not promised.

Editorial eligibility: complete editorial survivor for this utility/setup unit. Validation basis: editorial review only. Source inspection and code tests support scoped package capability, not observed customer comprehension, market validation or business outcomes.

## Claim-evidence record

| Claim | Source | Limit and treatment |
| --- | --- | --- |
| Tracking across named tools | SKILL.md; references/tags-and-events.md; lib/tag-events.mjs; lib/tag-requests.mjs | GA4/Google Ads/Meta have decoders; other tools require configured request contracts. Publish with the linked scope and evidence limits. |
| Shopping data checks | lib/commerce.mjs; config/commerce.example.json | Configured dataLayer shape, not completed purchases or counted sales. Publish with the no-purchases limit. |
| Investigate and retest original checks | references/agent-workflow.md; lib/action-plan.mjs; tests/actions.test.mjs | Host performs authorized changes; verifier checks complete, comparable browser reports. Publish with authorization and downstream limits. |
| Complete portable runtime included | All 48 upstream portable files; scripts/browser-qa/package.json and lockfile | Node/Chromium dependencies and source/site access are required. Publish with setup instructions. |
| Setup, reports, audits, traffic and scheduling guidance | SKILL.md and linked references | No scheduler, account connector, hosted execution or notifications are provisioned by copying the package. Publish with explicit host requirements. |
| MIT license and pinned provenance | LICENSE; UPSTREAM.md | Source revision is preserved; updates require review and integration. Publish. |
