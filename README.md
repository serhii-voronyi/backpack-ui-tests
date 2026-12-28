# Backpack UI tests

[![UI tests](https://github.com/serhii-voronyi/backpack-ui-tests/actions/workflows/ui-tests.yml/badge.svg)](https://github.com/serhii-voronyi/backpack-ui-tests/actions/workflows/ui-tests.yml)
[![Weekly regression](https://github.com/serhii-voronyi/backpack-ui-tests/actions/workflows/weekly-regression.yml/badge.svg)](https://github.com/serhii-voronyi/backpack-ui-tests/actions/workflows/weekly-regression.yml)

**[Latest Allure report](https://serhii-voronyi.github.io/backpack-ui-tests/)** (weekly run from US servers: 47 smoke, regression and API tests)

UI and API test automation for the public pages of the [Backpack](https://backpack.exchange) crypto exchange, with Python, pytest and Playwright. A portfolio project: it runs against the live production site, so it is built to cope with live data, site changes, region differences and rate limits.

## What this project shows

- **Modern UI automation:** Playwright, Page Object Model with components, fixtures, markers, role-based locators
- **API testing with the same tool:** Playwright's `APIRequestContext`
- **Test design:** ISTQB techniques (decision table, state transition, equivalence partitioning, error guessing, use case testing), named in each test. See [TEST_PLAN.md](TEST_PLAN.md)
- **Test reports:** an Allure HTML report with a screenshot of every failed UI test
- **Real engineering:** CI on every pull request, Docker, parallel runs, a weekly scheduled run, branch protection, traces on failure, pinned versions, a linter
- **Safe work with an AI agent:** rules, enforced permissions, and human review of every change (see [How AI was used](#how-ai-was-used))

## Tech stack

Python 3.10 · pytest · Playwright (pytest-playwright) · pytest-xdist · Ruff · Allure · Docker · GitHub Actions · Claude Code

## Project structure

```
backpack-ui-tests/
├── pages/                      # Page Object Model
│   ├── base_page.py            # thin base class: open() only
│   ├── *_page.py               # landing, trade, login, sign up, markets, forgot password
│   └── components/             # header, sidebar, top bar, search, chart panel, order book, order form
├── tests/
│   ├── ui/                     # 58 UI tests
│   ├── api/                    # 7 API test cases + their own conftest.py
│   └── data.py                 # fake test data (never submitted)
├── conftest.py                 # page fixtures, 10 s expect timeout, TEST_DELAY pause
├── pytest.ini                  # base_url, markers, traces and screenshots on failure
├── Dockerfile                  # official Playwright image, pinned version
├── .github/workflows/          # CI on every PR + weekly run of all tests except not_us
├── TEST_PLAN.md                # scope, approach, techniques, risks
└── CLAUDE.md                   # rules for the AI agent
```

## Run the tests

On Windows (PowerShell):

```powershell
git clone https://github.com/serhii-voronyi/backpack-ui-tests.git
cd backpack-ui-tests
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
playwright install chromium

pytest -m smoke -v
```

| Command | What it runs |
|---|---|
| `pytest -m smoke -v` | The 14 P1 tests (what CI runs on every PR) |
| `pytest -m regression -v` | P2 and P3: 44 UI tests + 7 API cases |
| `pytest tests/api -v` | Only the API tests (about 3 s, no browser) |
| `pytest -m regression -n 2` | Regression in 2 parallel workers: roughly halves the run time (measured on an earlier, smaller suite) |
| `pytest ... --headed` | Watch the browser |

**Please run it gently:** this is a live production site. Use at most 2 workers (`-n 2`). For long runs, add a pause after each test: `$env:TEST_DELAY = "5"`.

Other options: `PYTEST_BASE_URL` (or `--base-url`) points the tests at another address. A failed test keeps its trace and screenshot in `test-results/`; open a trace with `playwright show-trace <path>/trace.zip`.

### With Docker

The same image as CI:

```powershell
docker build -t backpack-ui-tests .
docker run --rm --ipc=host -v "${PWD}/test-results:/app/test-results" -v "${PWD}/allure-results:/app/allure-results" backpack-ui-tests
```

### Allure report

An HTML report of the last run. A failed UI test has a full-page screenshot attached.

Online: [Latest Allure report](https://serhii-voronyi.github.io/backpack-ui-tests/) of the weekly run on `main` (47 tests).

Locally (needs Node.js 22.18 or newer; install the command-line tool once):

```powershell
npm install -g allure@3.34.1

pytest -m smoke                  # every run replaces the results in allure-results/
allure generate allure-results   # builds the report in allure-report/
allure open                      # opens it in the browser
```

In CI: open a run in the [Actions tab](https://github.com/serhii-voronyi/backpack-ui-tests/actions), download `allure-report` (or `regression-allure-report` for the weekly run) from **Artifacts**, unzip it and double-click `index.html`. Reports are kept for 7 days.

## CI

- **On every pull request** (`ui-tests.yml`): `lint` (Ruff) and `smoke` (Docker, 2 workers). Both are required to merge into `main`.
- **Every Monday** (`weekly-regression.yml`): 47 tests (14 smoke + 26 regression UI + 7 API) from GitHub's US servers, sequential, with a 20 s pause after each test to stay under the site's rate limit. Tests marked `not_us` are skipped: the site differs for US visitors.
- Both workflows always upload a single-file Allure report as an artifact, passed or failed, kept for 7 days. Only the weekly report is also published to [GitHub Pages](https://serhii-voronyi.github.io/backpack-ui-tests/), passed or failed.
- On failure, traces and screenshots are uploaded for 7 days.

## How AI was used

I built this project step by step with two kinds of AI help, and I can explain every line.

- **An AI mentor (Claude, in chat):** helped me design the framework and write the P1 smoke tests, CI and Docker setup. I typed and ran the code, and studied each part.
- **An AI agent (Claude Code):** explored the live site and drafted most P2 and P3 tests and the API tests. My role: review its plan before any code (I changed it every time: technique names, region risks, flaky checks), review the diff, run the tests myself, and commit.

**How the agent is kept safe:**
- [CLAUDE.md](CLAUDE.md): project rules (public pages only, never submit forms, run gently), test design rules, and lessons learned
- [.claude/settings.json](.claude/settings.json): enforced permissions. Plan mode by default; the agent cannot `git push`, `git commit`, `git reset --hard` or `rm -rf`, and cannot edit CI, the Dockerfile or the pinned dependencies
- Browser exploration via Playwright MCP in an isolated browser (no logins)
- Every change goes through a pull request that I review

**Examples of what the agent did well, and what I caught:**
- It diagnosed real site changes from traces, screenshots and the live page ("Futures" became "Perps"; the sidebar now starts collapsed)
- It noticed that `expect(response).to_be_ok()` passes for a `204`, so negative API tests check the status directly
- I rejected forced technique labels, pixel-based checks and a waiting pattern that could catch a "Loading…" state
- It broke a file with `sed`; auto mode blocked its `git checkout`, and it fixed the file and reported it honestly. Now `CLAUDE.md` says: edit files with the Edit tool only

**Windows note:** `.mcp.json` starts Playwright MCP with `cmd /c npx ...`, which works on Windows only. On macOS or Linux, use `"command": "npx"` and remove `"/c"`.

## Lessons from testing a live site

- **The site changes without notice:** tests check the "before" state, so a changed default fails fast with a clear reason
- **Rate limits:** 4 parallel workers, and later a long sequential run from a cloud IP, got "Rate limit exceeded". The server, not the CPU, limits a test run against production. The weekly run hit the limit again when it grew from 33 to 47 tests, so its pause was doubled from 10 s to 20 s
- **Region differences:** the weekly run from US servers found 8 tests that differ for US visitors; they were marked `not_us`, not deleted. With newer tests for the same region-dependent pages, there are now 18 `not_us` tests
- **A test can pass for the wrong reason:** `to_be_hidden()` also passes when the element doesn't exist, and `to_be_ok()` passes for `204`

## Limitations

Public pages only: no login, no orders, no real funds. Production only (no public test environment). Desktop Chromium only. See [TEST_PLAN.md](TEST_PLAN.md) for the full scope.