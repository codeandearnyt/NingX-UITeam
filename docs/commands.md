# Commands

| Command | Input | Output |
|---|---|---|
| `/pick-style` | brief | Recommended structural + surface style, reason, matched skills |
| `/build-page` | brief | Design Read, plan, tokens, build, states, verification report |
| `/audit-ui` | file/route/URL | Prioritized P0/P1/P2 findings, hard gates, score |
| `/design-tokens` | brief | Semantic color/type/space/radius/motion token system |
| `/fix-typography` | optional target | Font role/scale/measure/loading fixes + checks |
| `/review-diff` | optional scope | Rules/skills review of changed UI files |
| `/ship-check` | optional scope | Final gates and ship/no-ship verdict |
| `/route-check` | prompt | Matched languages/bundles, full skills + all-skill digests |
| `/audit-security` | project [url] | Secrets/deps/SAST/auth/headers audit with PASS/FAIL/NOT VERIFIED |
| `/test-all` | project [url] | Full QA matrix + evidence report |
| `/ship-production` | project [url] | Completeness + build/tests + QA + security → SHIP/NO-SHIP |

Each command lives in `commands/<name>.md`. On harnesses without slash commands, open the file and follow its steps manually.
