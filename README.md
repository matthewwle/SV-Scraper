# SV Scraper

A scraper that looks for certain things, runs calculations, and outputs results to an easy-to-read CSV file.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

From the project root with the venv activated:

```bash
PYTHONPATH=src python -m sv_scraper.main
```

Or run the module directly:

```bash
python src/sv_scraper/main.py
```

## Project structure

- `src/sv_scraper/` – main package (scraping, calculations, CSV export)
- Configuration and targets will be documented here once added.
