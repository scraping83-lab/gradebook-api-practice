# gradebook-api

Gradebook helpers for Bellwood High (letter grades, class averages, curving). Four tests. Teachers report the suite "sometimes fails on the CI badge" and nobody knows which test or how often, so the badge gets ignored.

- `pytest` runs the suite (no dependencies beyond pytest).
- `flaky_report.py` reads the JUnit reports of several runs and scores each test by its failure rate (added in this task).
- `.github/workflows/flaky-watch.yml` runs the suite several times and opens, updates or closes an issue listing the flaky tests (added in this task).
