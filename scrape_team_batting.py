import pandas as pd

URL = "https://www.baseball-reference.com/register/team.cgi?id=7cbd80b1"
OUT_FILE = "team_batting_names_pa_ab.xlsx"


def find_team_batting_table(url: str) -> pd.DataFrame:
    tables = pd.read_html(url)

    for table in tables:
        columns = [str(column).strip() for column in table.columns]
        has_name = "Name" in columns or "Player" in columns
        if has_name and "PA" in columns and "AB" in columns:
            name_column = "Name" if "Name" in columns else "Player"
            result = table[[name_column, "PA", "AB"]].copy()
            result = result.rename(columns={name_column: "Name"})
            result = result[result["Name"].notna()]
            return result

    raise ValueError("Could not find a Team Batting table with Name/PA/AB columns.")


def main() -> None:
    batting = find_team_batting_table(URL)
    batting.to_excel(OUT_FILE, index=False)
    print(f"Saved {len(batting)} rows to {OUT_FILE}")


if __name__ == "__main__":
    main()