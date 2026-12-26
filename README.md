# NASA APOD Viewer & Archiver

A zero-dependency Python CLI tool that fetches NASA's daily Astronomy Picture of the Day (APOD), strips HTML tags from the explanation, prints the result to the terminal, and archives entries to a local JSON file without duplicates.

## What It Does
- **Fetches live APOD data** from `https://science.nasa.gov/wp-json/wp/v2/apod-basic` using `urllib.request.urlopen(..., timeout=10)`.
- **Handles list or object responses** (`data[0] if isinstance(data, list) else data`).
- **Cleans HTML markup** from the explanation field with `re.sub(r"<[^>]+>", "", raw_explanation).strip()`.
- **Prints summary output** in the terminal (`Title`, `Date`, `Link` preferring `hdurl` over `url`, and cleaned `Explanation`).
- **Archives with deduplication** into `apod_archive.json`, keyed by date (`YYYY-MM-DD`). Rerunning on the same date skips writing and prints `Already archived: YYYY-MM-DD`.
- **Handles errors cleanly** with `try`/`except` blocks for `HTTPError`, `URLError`, `TimeoutError`, and `json.JSONDecodeError`, exiting with status code `1`.

## Project Structure
```text
nasa-apod/
├── apod_viewer.py      # Fetches, cleans, displays, and archives APOD data
├── apod_archive.json   # Local JSON archive keyed by YYYY-MM-DD
└── README.md
```

## CLI Usage
There are no command-line flags or external packages to install. Run the script directly from the repository root:

1. Clone the repository:
   ```bash
   git clone https://github.com/kaylagreene911-lgtm/nasa-apod.git
   cd nasa-apod
   ```
2. Run the script:
   - **macOS / Linux:** `python3 apod_viewer.py`
   - **Windows:** `py apod_viewer.py`

Running a second time on the same day checks `if date_key in archive:` and outputs `Already archived: YYYY-MM-DD` instead of overwriting the record.

## JSON Archive Behavior
If `apod_archive.json` already exists, the script loads it with `json.load`; otherwise it initializes an empty dictionary. New entries are written with `json.dump(..., indent=2)` under the `YYYY-MM-DD` key using these fields:
- `date` (`apod.get("date", "")`)
- `title` (`apod.get("title", "")`)
- `url` (`apod.get("url", "")`)
- `explanation` (cleaned explanation text)

## Tech Stack
- **Language:** Python 3.x (standard library only — no `requirements.txt` needed)
- **Modules used:** `re`, `os`, `sys`, `json`, `urllib.request`, `urllib.error`
- **Storage:** Local JSON (`apod_archive.json`)

## Next Improvements
- Refactor into reusable functions (`fetch_apod`, `clean_text`, `save_to_archive`).
- Optionally store `hdurl` in `apod_archive.json` to match terminal output.
- Add optional local image downloading into an `images/` folder.
