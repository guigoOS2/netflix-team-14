"""Single entry point: Extract -> Transform -> Report -> Dashboard."""
import logging
from Netflix_team_14_Extract import extract_data
from Netflix_team_14_Transform import transform_data
from Netflix_team_14_Load_Report import load_report
from Netflix_team_14_Dashboard import generate_dashboard

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def run_pipeline():
    logging.info("Starting pipeline...")
    data = transform_data(*extract_data())
    load_report(data)
    image_path = generate_dashboard(data)
    logging.info("Saved executive dashboard to %s", image_path)
    logging.info("Pipeline completed successfully.")
    return data


if __name__ == "__main__":
    run_pipeline()
