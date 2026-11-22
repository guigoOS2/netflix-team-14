"""Create a reproducible executive overview from the demonstration dataset."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # Save graphics without opening a UI window.
import matplotlib.pyplot as plt


def generate_dashboard(data, output_path=None):
    if output_path is None:
        output_path = Path(__file__).resolve().parent.parent / "OUTPUT" / "netflix_dashboard.png"
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    movies_by_id = {movie.id: movie.title for movie in data["movies"]}
    users_by_id = {user.id: user.name for user in data["users"]}
    movie_counts = data["ranking"]
    user_counts = sorted(data["user_activity"].items(), key=lambda x: (-x[1], x[0]))
    ratings = [item.rating for item in data["history"]]

    fig = plt.figure(figsize=(12, 8), constrained_layout=True)
    axes = fig.subplot_mosaic([['kpi','kpi'],['movies','users'],['ratings','ratings']])

    # KPI summary
    kpi = axes['kpi']
    kpi.axis('off')
    kpi.set_title('Netflix Sample — Executive Overview', fontsize=17, fontweight='bold')
    line = (f"Watch events: {data['total_events']}     "
            f"Avg rating: {data['average_rating']:.2f}/5     "
            f"Most watched: {data['most_watched_movie']}")
    kpi.text(.5, .40, line, ha='center', va='center', transform=kpi.transAxes, fontsize=11)

    ax = axes['movies']
    ax.bar([movies_by_id[k] for k, _ in movie_counts], [v for _, v in movie_counts])
    ax.set_title('Views by movie')
    ax.set_ylabel('Watch events')
    ax.tick_params(axis='x', rotation=18)

    ax = axes['users']
    ax.bar([users_by_id[k] for k, _ in user_counts], [v for _, v in user_counts])
    ax.set_title('Watch events by user')
    ax.set_ylabel('Watch events')

    ax = axes['ratings']
    ax.hist(ratings, bins=[.5,1.5,2.5,3.5,4.5,5.5], rwidth=.8)
    ax.set_xticks([1,2,3,4,5])
    ax.set_title('Rating distribution')
    ax.set_xlabel('Rating (1–5)')
    ax.set_ylabel('Number of ratings')

    fig.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close(fig)
    return output_path
