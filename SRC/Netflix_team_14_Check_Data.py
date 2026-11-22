"""Quick inspection of the three source datasets."""
from pathlib import Path
import pandas as pd


def check_data():
    data_folder = Path(__file__).resolve().parent.parent / "DATA"
    for label, filename in (("MOVIES", "movies.csv"), ("USERS", "users.csv"), ("WATCH HISTORY", "watch_history.csv")):
        df = pd.read_csv(data_folder / filename)
        print(f"\n{label}: {len(df)} rows")
        print(df.head())


if __name__ == "__main__":
    check_data()
