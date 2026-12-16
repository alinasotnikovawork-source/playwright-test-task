# Event Booking — Playwright QA Exercise

A small event-booking application used as a Senior QA Engineer interview exercise. You'll log in, browse events, book tickets, and check out — then turn your attention to an existing Playwright suite that already covers this flow.

## What's in the app

- **Login page** — hardcoded demo credentials (see below).
- **Events page** — a list of seeded events with a search box.
- **Event details page** — description, price, live availability, and a quantity selector.
- **Checkout page** — order summary and an attendee details form.
- **Confirmation page** — booking summary once checkout completes.

The frontend is React + TypeScript + Vite. It talks to a small local Express API (also TypeScript) that serves fixed, seeded event data — there are no external services or network calls involved.

Demo login:

```
email:    admin@example.com
password: password123
```

## Running it

**Doing the exercise in Python?** You don't need to run the app or install Node.js. It's already
deployed at https://playwright-test-task.onrender.com, and the Python tests use that URL by default.
Go straight to [Python (pytest + Playwright)](#python-pytest--playwright).

The app sleeps when nobody is using it, so open the URL first and wait for the login page (up to about
a minute).

### Option A — GitHub Codespaces

Open this repository in a Codespace. Setup runs automatically (`npm install` and Playwright's browser install). Once it finishes:

```bash
npm start
```

This starts the API (port 3001) and the Vite dev server (port 5173) together. Open the forwarded port 5173 in the browser preview.

### Option B — Local machine

Requirements: Node.js 20+.

```bash
npm install
npx playwright install --with-deps chromium
npm start
```

Then visit http://localhost:5173.

## Running the tests

The suite exists in TypeScript and Python. **Pick the language you're most comfortable with** — you
only need to work in one of them.

Using a Codespace? Read [Seeing the browser in Codespaces](#seeing-the-browser-in-codespaces)
before running headed or debug mode.

### TypeScript (Playwright Test)

Keep the app running with `npm start` in a separate terminal. Then, from the repo root:

```bash
npm test              # run the full suite headlessly
npm run test:headed   # run with a visible browser
npm run test:debug -- tests/auth.spec.ts   # step through one file with the Inspector
npm run test:ui       # Playwright's UI mode, useful for debugging (local machine)
npm run test:ui:codespaces   # UI mode in a Codespace: open forwarded port 8080
npm run test:report   # open the last HTML report
```

The suite lives in `tests/`.

### Python (pytest + Playwright)

The same suite is also available in Python under `python/`, using `pytest` and
[`pytest-playwright`](https://pypi.org/project/pytest-playwright/). It's a line-for-line
port — same scenarios, same locators, same existing quirks — so you can do the exercise in either
language. If you choose Python, make your changes in `python/tests/`; you don't need to mirror them
in the TypeScript suite.

Requirements: Python 3.9+. Codespaces does this setup automatically; on your own machine, run:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium
```

Check your setup. A browser should open and the test should pass:

```bash
pytest --headed -k test_auth
```

Other useful commands, all from the `python` folder:

```bash
pytest                 # run the full suite headlessly
pytest --headed        # run with a visible browser
pytest --headed --slowmo 500              # same, slowed down so you can follow it
PWDEBUG=1 pytest -s --headed -k test_auth   # step through one file with the Inspector
pytest -k test_auth    # run a single file/test by name
```

`PWDEBUG=1 pytest ...` is for macOS and Linux. In Windows PowerShell, run `$env:PWDEBUG=1` first, then the
`pytest` command.

To test a local copy of the app instead, run `npm start` from the repo root and add
`--base-url http://localhost:5173` to any `pytest` command.

#### Opening a trace

A trace is a recording of a test run: every step with page snapshots, network calls and errors. Failed
tests save one automatically, along with a screenshot, in `python/test-results/`.

From the `python` folder:

1. Run the tests. Every failed test saves a trace:

   ```bash
   pytest
   ```

   Passing tests don't save one. If you need it, add `--tracing=on`.

2. Open the trace. Replace `<folder>` with the failed test's folder name in `test-results`:

   ```bash
   # On your own machine: opens in a new window
   playwright show-trace test-results/<folder>/trace.zip

   # In a Codespace: then open port 9323 from the Ports tab
   playwright show-trace --host 0.0.0.0 --port 9323 test-results/<folder>/trace.zip
   ```

3. Close the window, or press `Ctrl+C` in the terminal, when you're done.

Each `pytest` run clears `test-results/`, so open the trace before running the tests again.

### Seeing the browser in Codespaces

A Codespace has no screen of its own, so this one includes a small virtual desktop. Headed and debug
browser windows open there, for both TypeScript and Python:

1. In the **Ports** tab, open port **6080** ("Desktop") in your browser.
2. Click **Connect** and enter the password `vscode`.
3. Run a headed or debug command from the Codespace terminal. The window appears in the desktop tab.

To pause at a specific line, add `await page.pause()` (TypeScript) or `page.pause()` (Python) and run
headed. For TypeScript, add `-- --workers=1` to `npm run test:headed` to open one window at a time.

If you see `Missing X server or $DISPLAY`, your Codespace was created before the desktop was added: run
**Codespaces: Rebuild Container** from the Command Palette. Keep the forwarded ports private.

## Your assignment

Budget roughly **2–3 hours**. You do not need to finish everything — prioritize and be ready to explain your choices and trade-offs.

1. **Run the suite** and see what passes and what doesn't.
2. **Investigate the failure(s).** At least one test fails consistently. Find the root cause — in the test, the app, or both — before changing anything.
3. **Fix it.** Make the failing test pass in a way that reflects the actual, correct behavior of the application (not just a change that silences the assertion).
4. **Review the rest of the suite** for reliability and maintainability issues. Things to consider: test isolation, locator strategy, setup duplication, waiting strategy, assertion style, and general structure. You don't have to fix everything you find — a prioritized list with reasoning is valuable on its own.
5. **Refactor the issues you consider most important.** Pick a handful, not all of them, and make the changes.
6. **Add one or two tests** for behavior you think is currently under-tested.
7. **Write up your findings** — a short `NOTES.md` (or similar) covering what you found, what you fixed, what you'd do next if you had more time, and how you'd wire this suite into CI.

## What to submit

- Your modified repository (or a diff/patch/PR against this one).
- Your notes/write-up from step 7.
- Any new or modified test files.

## A few things worth knowing going in

- The API has two endpoints that look similar — the event details page calls both of them.
- Playwright configuration in this repo is intentionally minimal in a few places. You're welcome to improve it as part of your review.
- There is no hidden "correct" refactor — reasonable, well-justified choices are what we're evaluating, not a specific diff.

Good luck, and feel free to ask questions about the exercise itself (not about the bugs — finding those is the point).
