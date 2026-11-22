# Netflix Team 14 — Executive Overview and Agile Sprint

This repository contains a **classroom demonstration**, using a tiny fictional movie dataset, of a Python ETL pipeline and an Agile project management sprint. It addresses **Challenge 5: Executive Dashboard for Netflix Management** from the assignment.

## Business question
*If presenting to Netflix executives, which KPIs would you monitor?*

This demonstration tracks: watch events, average rating, most watched title, movie ranking, user activity, and rating distribution. It cannot infer Netflix's real audience preferences or financial performance.

## What the pipeline does
1. **Extract** — Read `DATA/movies.csv`, `DATA/users.csv`, `DATA/watch_history.csv` with pandas, validate headers and map rows into records.
2. **Transform** — Count viewing events and ratings, compute popularity rankings, reject missing IDs or an empty watch history.
3. **Load Report** — Print the computed report in the terminal.
4. **Executive Dashboard** — Save a PNG chart to `OUTPUT/netflix_dashboard.png`.

## Project structure
```text
netflix-team-14/
├── DATA/                       # 3 sample CSV files
├── SRC/
│   ├── Netflix_team_14_Extract.py
│   ├── Netflix_team_14_Transform.py
│   ├── Netflix_team_14_Load_Report.py
│   ├── Netflix_team_14_Dashboard.py
│   ├── Netflix_team_14_Complete_Pipeline.py
│   ├── Netflix_team_14_Main.py  # compatibility entry point
│   └── Netflix_team_14_Check_Data.py
├── OUTPUT/                     # generated dashboard
├── tests/                      # basic regression tests
├── requirements.txt
└── .gitignore
```

## Setup and execution
Run from the repository root:

```bash
python -m pip install -r requirements.txt
python SRC/Netflix_team_14_Complete_Pipeline.py
```

Optional: `python -m unittest discover -s tests -v`

## Verified sample results
| Metric | Value |
|---|---|
| Total watch events | 6 |
| Average rating | 4.33 / 5 |
| Most watched movie | The Matrix (3 events) |
| Most active user | Linus (3 events) |

## Technical notes
- Python 3.10+ recommended; external packages: pandas and matplotlib.
- `logging`, `pathlib` and `collections` are in the standard library; they do not belong in `requirements.txt`.
- The script outputs a *report and image*. It does not load results to a production database.
- `.gitignore` excludes future Python cache files; files already tracked must be removed from the Git index separately.
