import unittest
from python_example import stable_by_score


class Tests(unittest.TestCase):
    def test_equal_scores_keep_input_order(self):
        rows = [{"id":"a","score":2},{"id":"b","score":1},{"id":"c","score":2}]
        self.assertEqual([x["id"] for x in stable_by_score(rows)], ["b","a","c"])
        self.assertEqual([x["id"] for x in rows], ["a","b","c"])


if __name__ == "__main__":
    unittest.main()
