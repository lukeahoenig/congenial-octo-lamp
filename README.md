 # congenial-octo-lamp

Simple Python scraper that exports **Team Batting** data (Name, PA, AB) from Baseball Reference to Excel.

## Setup

1. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies from `requirements.txt`:

   ```bash
   pip install -r requirements.txt
   ```

## Run

```bash
python scrape_team_batting.py
```

The script writes output to:

- `team_batting_names_pa_ab.xlsx`

## Notes

- If Baseball Reference changes column names, the script accepts either `Name` or `Player` plus `PA` and `AB`.
