# Test plan: Backpack exchange (public pages)

## Scope

**In scope:** the public pages of https://backpack.exchange and its public market data API.
- UI: landing page, trade page (order book, chart tabs, order form for guests: filled, never submitted), Log in and Sign up forms (filled, never submitted), app top bar (search, Log in, Sign up), sidebar, Markets page
- API: `GET /api/v1/markets` and `GET /api/v1/ticker` on https://api.backpack.exchange

**Out of scope, and why:**

| What | Why |
|---|---|
| Anything after login, placing orders | Needs a real account and real funds |
| Google and Apple sign-in | Third-party pages |
| The price chart | A canvas: locators can't see inside it |
| Exact prices and volumes | They change every second: only formats are checked |
| Region-specific content for US visitors | Can't be seen from outside the US (see Risks) |

## Approach

- **Risk-based priorities:** P1 = the paths most users take (does the trade page work, can a guest reach Log in / Sign up); P2 = secondary paths (e.g. order form side, type and fields, chart tabs, Markets time range); P3 = rarely used links and features (e.g. the "/" search shortcut, scrolling the Markets page) and negative cases (e.g. letters in the Price field).
- **Test levels:** UI tests (Playwright, Page Object Model with components) and a small API test example (Playwright `APIRequestContext`). Data checks belong at the API level: one API test takes about 0.3 s, one UI test about 4 s.
- **Test design techniques** (ISTQB), named in a comment above each test:

| Technique | Where | Example |
|---|---|---|
| Decision table | Log in form, Sign up form | 3 conditions (email, password, Terms) -> is "Open account" enabled? 6 rows |
| State transition | Order book tabs, sidebar, More menu, Markets Movers and time range, order form Buy / Sell and Limit / Market, chart tabs | Book -> Trades -> Book; collapsed -> expanded; Limit -> Market: the Price field is gone |
| Equivalence partitioning | Trade page markets, search, order form Price field, API markets and ticker | One market per class: spot and perpetual; Price: a number is accepted, letters are ignored |
| Error guessing | Unknown market, search with no match, API unknown or missing symbol | `NOTREAL_USD` -> "Market Not Found" (UI) / 204 (API) |
| Use case testing | Top bar and Log in page links, sidebar Trade menu, "/" search shortcut, Tab key in the order form | A guest follows "Log in" -> `/login`; presses "/" -> search opens, ready to type |
| None fits (said so in the comment) | Markets page opens, scrolling to "Macro Calendar" | One action, nothing to vary |

## Suites and where they run

| Suite | Marker | Tests | Runs |
|---|---|---|---|
| Smoke (P1) | `smoke` | 14 UI | CI on every pull request (required to merge), and the weekly CI run |
| Regression (P2, P3) | `regression` | 44 UI + 7 API cases | Weekly CI run (26 UI + 7 API: without `not_us`), and all of it locally |
| Not for US visitors | `not_us` | 18 UI (inside regression) | Locally only: skipped in the weekly US run |

The weekly CI run (Mondays, from GitHub's US servers) runs everything except `not_us`: 47 tests (14 smoke + 26 regression UI + 7 API). Its Allure report is public: https://serhii-voronyi.github.io/backpack-ui-tests/. The smoke report of a pull request is only an artifact of its run.

Code style (Ruff) is checked in CI on every pull request too.

## Environment

- **Production only:** Backpack has no public test environment. The address can be changed with `PYTEST_BASE_URL` (e.g. for a staging server).
- **Browser:** Chromium, 1280x720 viewport (desktop layout), headless in CI.
- **Same environment everywhere:** CI runs the tests in the official Playwright Docker image; Playwright and other packages are pinned to exact versions.

## Entry and exit criteria

- **Entry:** a pull request with tests that pass locally; Ruff clean.
- **Exit (merge):** `lint` and `smoke` green in CI (enforced by branch protection), and the diff reviewed by me, also when written by the AI agent.

## Risks and how they are handled

| Risk | Handling |
|---|---|
| The live site changes without notice (e.g. "Futures" -> "Perps", sidebar now starts collapsed) | Weekly run catches it; tests check the "before" state so a changed default fails fast and clearly; traces show what changed |
| The site's rate limit ("Rate limit exceeded") | At most 2 parallel workers; the weekly run is sequential with a 20 s pause after each test (`TEST_DELAY`) |
| Region differences (CI runs in the US) | Assertions use text common to all regions; tests that can't avoid it are marked `not_us` |
| Live data (prices, volumes) | Checked by pattern (e.g. `^\d+(\.\d+)?$`), never by value |
| Slow page loads | Expect timeout raised to 10 s; pages are opened with `domcontentloaded` |
| Flaky failures are hard to analyse | Trace and screenshot kept for every failed test, uploaded from CI for 7 days |

## Not done on purpose

Visual comparison, performance and load testing, accessibility audits, mobile layouts: out of scope for a public-pages portfolio project. Load testing against a production site would also be inappropriate.