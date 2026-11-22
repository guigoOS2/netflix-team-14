"""Extract and adapt the three Netflix sample CSV datasets."""
import logging
from pathlib import Path
import pandas as pd


def extract_data():
    logging.info("Extracting data...")
    data_folder = Path(__file__).resolve().parent.parent / "DATA"

    movies_df = pd.read_csv(data_folder / "movies.csv")
    users_df = pd.read_csv(data_folder / "users.csv")
    history_df = pd.read_csv(data_folder / "watch_history.csv")

    required = (
        (movies_df, {"movie_id", "title", "genre"}, "movies.csv"),
        (users_df, {"user_id", "name"}, "users.csv"),
        (history_df, {"user_id", "movie_id", "rating"}, "watch_history.csv"),
    )
    for frame, columns, filename in required:
        missing = columns.difference(frame.columns)
        if missing:
            raise ValueError(f"{filename} is missing columns: {', '.join(sorted(missing))}")

    movies_df = movies_df.rename(columns={"movie_id": "id"})
    users_df = users_df.rename(columns={"user_id": "id"})

    movies = list(movies_df.itertuples(index=False))
    users = list(users_df.itertuples(index=False))
    history = list(history_df.itertuples(index=False))
    return movies, users, history


if __name__ == "__main__":
    extracted = extract_data()
    print("Extracted records (movies, users, watch events):", tuple(map(len, extracted)))
