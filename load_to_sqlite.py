import sqlite3
import pandas as pd
from pathlib import Path

CSV_PATH = Path("data/football_results.csv")
DB_PATH = Path("data/football.db")

def main():
    print(f"Reading {CSV_PATH} ...")
    df = pd.read_csv(CSV_PATH)

    df["date"] = pd.to_datetime(df["date"])
    df["year"] = df["date"].dt.year
    df["total_goals"] = df["home_score"] + df["away_score"]
    df["result"] = df.apply(
        lambda r: "home_win" if r.home_score > r.away_score
        else ("away_win" if r.away_score > r.home_score else "draw"), axis=1
    )

    print(f"Loaded {len(df):,} rows, {len(df.columns)} columns.")

    conn = sqlite3.connect(DB_PATH)
    df.to_sql("matches", conn, if_exists="replace", index=False)

    conn.execute("CREATE INDEX IF NOT EXISTS idx_home ON matches(home_team)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_away ON matches(away_team)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_year ON matches(year)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_tournament ON matches(tournament)")
    conn.commit()
    conn.close()

    print(f"Done. Database written to {DB_PATH}")

if __name__ == "__main__":
    main()