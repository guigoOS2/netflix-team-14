"""Compute viewing metrics from extracted sample records."""
import logging
from collections import Counter
from Netflix_team_14_Extract import extract_data


def transform_data(movies, users, history):
    logging.info("Transforming data...")
    if not history:
        raise ValueError("Cannot calculate watch metrics: watch_history.csv is empty")

    movie_by_id = {movie.id: movie for movie in movies}
    user_by_id = {user.id: user for user in users}
    for item in history:
        if item.movie_id not in movie_by_id:
            raise ValueError(f"Unknown movie_id in watch history: {item.movie_id}")
        if item.user_id not in user_by_id:
            raise ValueError(f"Unknown user_id in watch history: {item.user_id}")

    total_events = len(history)
    average_rating = sum(float(item.rating) for item in history) / total_events
    movie_views = Counter(item.movie_id for item in history)
    user_activity = Counter(item.user_id for item in history)

    ranking = sorted(movie_views.items(), key=lambda item: (-item[1], item[0]))
    most_watched_id = ranking[0][0]
    most_active_id = sorted(user_activity.items(), key=lambda item: (-item[1], item[0]))[0][0]

    return {
        "total_events": total_events,
        "average_rating": average_rating,
        "most_watched_movie": movie_by_id[most_watched_id].title,
        "most_active_user": user_by_id[most_active_id].name,
        "ranking": ranking,
        "movies": movies,
        "users": users,
        "history": history,
        "movie_views": dict(movie_views),
        "user_activity": dict(user_activity),
    }


if __name__ == "__main__":
    result = transform_data(*extract_data())
    print("Watch events:", result["total_events"])
    print("Average rating:", round(result["average_rating"], 2))
