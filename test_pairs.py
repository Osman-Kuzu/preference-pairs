import unittest
from pairs import build_pairs


class PairsTest(unittest.TestCase):
    def test_scores_choose_winner_and_skip_ties(self):
        rows = [
            {"prompt": "p", "candidate_a": "a", "candidate_b": "b", "score_a": 2, "score_b": 1},
            {"prompt": "tie", "candidate_a": "a", "candidate_b": "b", "score_a": 1, "score_b": 1},
        ]
        self.assertEqual(build_pairs(rows), [{"prompt": "p", "chosen": "a", "rejected": "b"}])


if __name__ == "__main__":
    unittest.main()
