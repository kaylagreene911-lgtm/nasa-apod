import re
import json
import urllib.request

URL = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

with urllib.request.urlopen(URL, timeout=10) as response:
    raw_text = response.read().decode("utf-8")
    data = json.loads(raw_text)

apod = data[0] if isinstance(data, list) else data
print("Title:", apod.get("title"))
print("Date:", apod.get("date"))
print("Link:", apod.get("hdurl") or apod.get("url"))
raw_explanation = apod.get("explanation", "")
clean_explanation = re.sub(r"<[^>]+>", "", raw_explanation).strip()
print("\nExplanation:\n", clean_explanation)