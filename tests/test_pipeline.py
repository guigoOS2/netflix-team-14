"""Regression tests for the six-event classroom dataset."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "SRC"))
from Netflix_team_14_Extract import extract_data
from Netflix_team_14_Transform import transform_data
from Netflix_team_14_Dashboard import generate_dashboard


class TestNetflixPipeline(unittest.TestCase):
    def test_extract_and_metrics(self):
        movies, users, history = extract_data()
        self.assertEqual((len(movies), len(users), len(history)), (3, 3, 6))
        result = transform_data(movies, users, history)
        self.assertEqual(result['total_events'], 6)
        self.assertAlmostEqual(result['average_rating'], 26/6)
        self.assertEqual(result['most_watched_movie'], 'The Matrix')
        self.assertEqual(result['most_active_user'], 'Linus')
        self.assertEqual(result['ranking'], [(1,3),(2,2),(3,1)])

    def test_empty_history_rejected(self):
        movies, users, _ = extract_data()
        with self.assertRaisesRegex(ValueError, 'empty'):
            transform_data(movies, users, [])

    def test_unknown_movie_rejected(self):
        from collections import namedtuple
        movies, users, _ = extract_data()
        Watch = namedtuple('Watch', 'user_id movie_id rating')
        with self.assertRaisesRegex(ValueError, 'Unknown movie_id'):
            transform_data(movies, users, [Watch(101,999,5)])

    def test_dashboard_file_created(self):
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as temp:
            target = Path(temp) / 'dash.png'
            generated = generate_dashboard(transform_data(*extract_data()), target)
            self.assertEqual(generated, target)
            self.assertGreater(target.stat().st_size, 1000)


if __name__ == '__main__':
    unittest.main()
