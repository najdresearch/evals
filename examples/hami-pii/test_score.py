import unittest

from score import evaluate, measure, metrics


class ScoreTest(unittest.TestCase):
    def test_partial(self):
        gold = [{"start": 1, "end": 4}]
        row = measure("📩A B", gold, [{"start": 1, "end": 2}] * 2)
        self.assertEqual((row["miss"], row["exposed"], row["incomplete"]), (1, 1, 1))
        self.assertEqual(metrics(row)["f1"], 0.66666667)
        self.assertEqual(metrics(measure("📩A B", gold, gold))["f1"], 1)

    def test_clean(self):
        row = measure("أ", [], [{"start": 0, "end": 1}])
        self.assertEqual(metrics(row)["clean_alarm"], 1)
        self.assertIsNone(metrics(row)["leakage"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            evaluate({"id": {}}, {})
        for a, b in [(-1, 1), (0, 2), (True, 1), (0, 0)]:
            with self.assertRaises(ValueError):
                measure("a", [], [{"start": a, "end": b}])

    def test_coverage_and_controls(self):
        from run import report

        span = {"start": 0, "end": 1}
        data = {
            "a": dict(text="أ", spans=[span], language="ar", sector="hr"),
            "b": dict(text="B", spans=[], language="en", sector="hr"),
        }
        r = report(data, data)
        self.assertEqual(r["all"]["fully_covered"], 1)
        self.assertEqual(r["sector"]["hr"]["clean_accuracy"], 1)
        self.assertIsNone(r["language"]["en"]["fully_covered"])
        self.assertIsNone(r["language"]["ar"]["clean_accuracy"])
