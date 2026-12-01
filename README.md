# Coursera POM Framework (Python + Playwright)

Simple Page Object Model framework automating three Coursera scenarios:

1. Search "Web Development", apply Beginner + English filters, print name/duration/rating of the first two courses.
2. Search "language learning" and print all available language filter options.
3. Fill the "For Enterprise" form with an invalid email and capture the validation error.

A full-page screenshot is saved at the end of every scenario (and automatically on test failure) in `screenshots/`.

## Structure

```
config/settings.py          URLs, browser options, test data (overridable via env vars)
pages/base_page.py          Common actions (open, wait, safe text, screenshot)
pages/home_page.py          Search box, "For Enterprise" link
pages/search_results_page.py Filters, result cards, language options
pages/course_page.py        Course name, duration, rating
pages/enterprise_page.py    Enterprise contact form
utils/screenshot.py         Timestamped full-page screenshot helper
tests/conftest.py           Browser/page fixtures + failure screenshots
tests/test_coursera.py      The three scenarios as pytest tests
main.py                     Standalone runner (same flow as the original script)
```

## Setup

```powershell
pip install -r requirements.txt
python -m playwright install chromium
```

Behind a corporate TLS proxy, if the browser download fails with `unable to get local issuer certificate`, run
`$env:NODE_OPTIONS='--use-system-ca'` first so Node trusts the Windows certificate store.

## Run

```powershell
python -m pytest              # all tests (headed, slow_mo 500ms)
python -m pytest -k enterprise
python main.py                # standalone script

$env:HEADLESS='true'; $env:SLOW_MO='0'; python -m pytest   # fast headless run
```

Environment variables: `BASE_URL`, `HEADLESS` (default `false`), `SLOW_MO` (default `500`), `DEFAULT_TIMEOUT` (default `30000`).
