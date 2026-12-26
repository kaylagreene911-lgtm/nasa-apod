import json
import os
import re
import sys
import urllib.error
import urllib.request

URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

try:
    with urllib.request.urlopen(URL, timeout=10) as response:
        raw_text = response.read().decode("utf-8")
        data = json.loads(raw_text)
except urllib.error.HTTPError as e:
    print(f"HTTP error from NASA API: {e.code} {e.reason}")
    sys.exit(1)
except urllib.error.URLError as e:
    print(f"Network error contacting NASA API: {e.reason}")
    sys.exit(1)
except TimeoutError:
    print("Request to NASA API timed out.")
    sys.exit(1)
except json.JSONDecodeError as e:
    print(f"Failed to parse JSON from NASA API: {e}")
    sys.exit(1)

apod = data[0] if isinstance(data, list) else data
print("Title:", apod.get("title"))
print("Date:", apod.get("date"))
print("Link:", apod.get("hdurl") or apod.get("url"))
raw_explanation = apod.get("explanation", "")
clean_explanation = re.sub(r"<[^>]+>", "", raw_explanation).strip()
print("\nExplanation:\n", clean_explanation)

entry = {
    "date": apod.get("date", ""),
    "title": apod.get("title", ""),
    "url": apod.get("url", ""),
    "explanation": clean_explanation,
}

archive_file = "apod_archive.json"

if os.path.exists(archive_file):
    try:
        with open(archive_file, "r", encoding="utf-8") as f:
            archive = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Failed to parse existing archive {archive_file}: {e}")
        sys.exit(1)
else:
    archive = {}

date_key = entry["date"]

if date_key in archive:
    print(f"\nAlready archived: {date_key}")
else:
    archive[date_key] = entry
    with open(archive_file, "w", encoding="utf-8") as f:
        json.dump(archive, f, indent=2)
    print(f"\nSaved {date_key} to {archive_file}")
