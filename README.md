# NASA APOD Viewer & Archiver

A lightweight Python script that fetches NASA's daily Astronomy Picture of the Day (APOD), strips HTML formatting from the explanation, prints the result in the terminal, and saves entries to a local JSON archive without duplicates.

## Features

- **Live API fetch:** Pulls daily data from NASA's public APOD endpoint (`https://science.nasa.gov/wp-json/wp/v2/apod-basic`) using Python's standard library (`urllib.request`, `json`).
- **Text cleanup:** Strips raw HTML tags from the explanation text using regular expressions (`re`).
- **Local JSON archiving:** Stores entries in `apod_archive.json`, keyed by date (`YYYY-MM-DD`).
- **Deduplication:** Checks if today's date is already archived before writing, so rerunning the script won't create duplicate records.
- **No external dependencies:** Runs with built-in Python modules only.

## Project Structure

```text
nasa-apod/
├── apod_viewer.py      # Fetches, cleans, displays, and archives APOD data
├── apod_archive.json   # Local JSON archive keyed by date
└── README.md
```

## How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/kaylagreene911-lgtm/nasa-apod.git](https://github.com/kaylagreene911-lgtm/nasa-apod.git)
   cd nasa-apod
   ```

2. **Run the script (Windows):**
   ```powershell
   py apod_viewer.py
   ```
   *(On macOS/Linux, use `python3 apod_viewer.py`.)*

3. **Verify deduplication:** Run the script a second time on the same day. Instead of saving a duplicate, it prints `Already archived: YYYY-MM-DD`.

## Sample Output

```text
Title: NGC 1365: The Great Barred Spiral Galaxy
Date: 2026-12-21
Link: [https://assets.science.nasa.gov/content/dam/science/cds/apod/apod/2026/december/NGC1365_Bayliss.jpg](https://assets.science.nasa.gov/content/dam/science/cds/apod/apod/2026/december/NGC1365_Bayliss.jpg)

Explanation:
 Explanation: Have you heard of island universes? They are called galaxies now. The featured image shows foreground stars in the Milky Way, and galaxy NGC 1365, called the Great Barred Spiral Galaxy, like an island surrounded by emptier space where the stars are scattered thinly. However, it is not completely isolated, as it is part of the Fornax Cluster of Galaxies. The central bar is easily visible (compare it with the Whirlpool Galaxy), but this could be a double-barred galaxy. The bar drives gas into an accretion disk that feeds and spins up its central supermassive black hole. X-ray observations tell us that this black hole is spinning close to the speed of light. More recently, infrared observations pierced through the dust to show details of intense star formation at a rate 10 times higher than in our Milky Way. This galaxy is roughly 60 million light-years away from us, a faraway island in the cosmic ocean. Tomorrow's image: what's next?

Saved 2026-12-21 to apod_archive.json
```

On a second run the same day:
```text
Already archived: 2026-12-21
```

## Requirements

- Python 3.x (developed and tested on Python 3.14)
- Active internet connection

## Planned Improvements

- Add `try`/`except` error handling for network timeouts (such as SSL handshake timeouts) and HTTP errors.
- Refactor the script into reusable functions (`fetch_apod`, `clean_text`, `save_to_archive`).
- Optionally download the daily APOD image to a local `images/` folder.