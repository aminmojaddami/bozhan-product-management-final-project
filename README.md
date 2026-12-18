# BimehBazaar Smart Pick — Bozhan Final Project

A bilingual product-management proposal and clickable prototype for an optional third-party motor-insurance recommendation guide.

## Start here

- **Overview:** `index.html`
- **Complete proposal:** `document.html`
- **Research and evidence:** `research.html`
- **Clickable prototype:** `prototype.html`
- **Author profile:** `profile.html`
- **Sources and links:** `resources.html`

The prototype is illustrative, not a production quote or a validated insurance recommendation. Some insurer names and claim-quality metrics are based on reviewed sources; displayed prices, installment terms and coverage ceilings are demonstration data. Read the caveats on the prototype and Q6 page before interpreting results.

## Run locally

Python 3 is sufficient. On Windows PowerShell:

```powershell
cd "path\to\the\project"
python -m http.server 8765 --bind 127.0.0.1
```

Open <http://127.0.0.1:8765/>. A local URL is for preview only, not a shareable reference.

## Rebuild generated pages

The five content pages are generated from Markdown by `build_site.py`. The hand-written prototype is not generated.

```powershell
$env:PYTHONPATH = ".local-deps"
python build_site.py
```

The project-specific Markdown dependency in `.local-deps` is intentionally not committed. If the build environment does not already provide `markdown`, install the package in a virtual environment, then run with that environment's Python. Do not commit local dependency folders.

## Languages and sources

Persian sources live at the project root. English translations live in `en/` with matching filenames. `task_plan.md`, `findings.md` and `progress.md` preserve project status, evidence decisions and handoff context.

## Privacy and repository contents

This repository excludes raw saved BimehBazaar pages, scraped datasets, local build dependencies, and pre-humanization backups. It includes the sanitized comparison screenshots and the profile/resume assets currently linked from the website. Keep repository visibility private unless Amin explicitly approves making it public after a separate privacy and rights review.

Do not put customer identifiers, OTPs, credentials, live quote URLs, or unredacted source captures in the repository.

## Change tracking

See `EDIT_LOG.md` for project changes to date and a section where Amin can record edits he makes.

## License

Project content and personal/profile assets are not licensed for reuse by default. Third-party assets retain their own licenses; see `resources.html` and asset notices. Do not treat this repository as granting rights to the BimehBazaar data, screenshots, logos or datasets.
