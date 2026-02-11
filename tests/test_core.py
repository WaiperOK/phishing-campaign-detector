import unittest

from phishing_campaign_detector.core import classify


class TestCore(unittest.TestCase):
    def test_risky_scores_higher(self) -> None:
        safe = classify("internal note")
        risky = classify("public admin token leaked")
        self.assertGreater(risky["score"], safe["score"])


if __name__ == "__main__":
    unittest.main()
