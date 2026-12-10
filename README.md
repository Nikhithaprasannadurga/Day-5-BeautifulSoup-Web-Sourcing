# Day 5 - BeautifulSoup Web Sourcing

## Objective
Use Python Requests and BeautifulSoup to retrieve a public webpage, identify structural HTML tables, extract table headers and rows, and save the extracted data as CSV files.

## Project files
- `main.py` - complete table extraction script
- `requirements.txt` - Python dependencies
- `outputs/` - CSV files created when the script runs

## Run in Windows PowerShell / VS Code
1. Extract the ZIP.
2. Open the extracted folder in VS Code.
3. Open Terminal -> New Terminal.
4. Run these commands one by one:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

If PowerShell blocks activation, skip the activation command and run the install and execution commands using the same Python interpreter.

## What the script does
1. Sends an HTTP GET request to a public Wikipedia page.
2. Parses the returned HTML with BeautifulSoup.
3. Finds structural tables with the `wikitable` CSS class.
4. Reads table rows (`tr`) and header/data cells (`th`, `td`).
5. Cleans whitespace and citation markers.
6. Converts each extracted table to a pandas DataFrame.
7. Saves each table in `outputs/extracted_table_N.csv`.

## Target page
https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population

The target is an example public page and may change its HTML structure. If the website changes or blocks automated requests, the script reports the issue. You can replace `TARGET_URL` with another public page after checking its Terms of Use, robots.txt and rate limits.

## Important responsible-sourcing notes
- Scrape only public pages and data you are allowed to access.
- Respect the site's Terms of Use, robots.txt, rate limits and attribution requirements.
- Do not bypass logins, paywalls, CAPTCHAs or access controls.
- Keep request frequency low; this script makes one page request.
