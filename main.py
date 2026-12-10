"""
Day 5 - BeautifulSoup Web Sourcing
Extracts HTML tables from a public Wikipedia page and saves them as CSV files.

Run:
    python main.py

Use this only with public pages that permit automated access.
Check the site's Terms of Use, robots.txt and rate limits before scraping.
"""
from pathlib import Path
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# Public example page containing structural HTML tables.
TARGET_URL = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"

HEADERS = {
    "User-Agent": "EducationalTableExtractor/1.0 (learning project; contact: student@example.com)"
}

def clean_text(value: str) -> str:
    """Normalize whitespace and remove citation markers from cell text."""
    value = re.sub(r"\[\s*\d+\s*\]", "", value)
    return " ".join(value.split()).strip()

def extract_html_tables(url: str) -> list[pd.DataFrame]:
    """Fetch a page and convert each HTML table into a pandas DataFrame."""
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    html_tables = soup.select("table.wikitable")

    if not html_tables:
        raise ValueError("No wikitable HTML tables found on the target page.")

    extracted = []
    for index, table in enumerate(html_tables, start=1):
        # Read table rows and cells structurally using BeautifulSoup.
        rows = []
        for tr in table.select("tr"):
            cells = tr.find_all(["th", "td"], recursive=False)
            values = [clean_text(cell.get_text(" ", strip=True)) for cell in cells]
            if values:
                rows.append(values)

        if len(rows) < 2:
            continue

        # Build consistent column names from the first header row.
        headers = rows[0]
        width = max(len(row) for row in rows)
        headers = headers + [f"Column_{i}" for i in range(len(headers) + 1, width + 1)]
        normalized_rows = [
            row + [""] * (width - len(row))
            for row in rows[1:]
        ]

        frame = pd.DataFrame(normalized_rows, columns=headers[:width])
        frame = frame.dropna(how="all")
        if not frame.empty:
            extracted.append(frame)

    return extracted

def main():
    print("Fetching public webpage...")
    print(f"URL: {TARGET_URL}")

    try:
        tables = extract_html_tables(TARGET_URL)
    except requests.RequestException as exc:
        print(f"Network/request error: {exc}")
        print("Check your internet connection and whether the site allows access.")
        return
    except Exception as exc:
        print(f"Extraction error: {exc}")
        return

    if not tables:
        print("No usable tables were extracted.")
        return

    print(f"\nFound {len(tables)} table(s).")
    for number, frame in enumerate(tables, start=1):
        output_file = OUTPUT_DIR / f"extracted_table_{number}.csv"
        frame.to_csv(output_file, index=False, encoding="utf-8-sig")
        print(f"\nTable {number}: {frame.shape[0]} rows x {frame.shape[1]} columns")
        print(frame.head(5).to_string(index=False))
        print(f"Saved: {output_file}")

    print(f"\nDone. Check the '{OUTPUT_DIR.name}' folder for CSV files.")

if __name__ == "__main__":
    main()
