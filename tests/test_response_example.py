"""Checks for the synthetic two-wave lesson."""

from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from pathlib import Path
import unittest

from commons_engine import Engine, parse
from research.response_example.model import CHANGES, Wave, main, obstacles, possible_orders


def fixture(name):
    path = Path(__file__).resolve().parents[1] / "fixtures" / name / "knowledge.json"
    return Engine(parse(path.read_bytes()))


def run(text):
    with redirect_stdout(StringIO()) as output:
        main(text.split())
    return output.getvalue()


class ResponseTests(unittest.TestCase):
    def test_different_denominators(self):
        a, b = Wave(10, 5, 4), Wave(10, 10, 7)
        self.assertGreater(a.observed, b.observed)
        self.assertEqual(a.bounds, (Fraction(2, 5), Fraction(9, 10)))
        self.assertEqual(possible_orders(a, b), ("<", "=", ">"))
        self.assertEqual(possible_orders(Wave(10, 10, 8), b), (">",))
        self.assertEqual(possible_orders(Wave(10, 9, 7), b), ("=", ">"))

    def test_discrete_ties(self):
        a, b = Wave(3, 2, 1), Wave(2, 2, 1)
        self.assertEqual(a.observed, b.observed)
        self.assertEqual(possible_orders(a, b), ("<", ">"))
        self.assertEqual(possible_orders(Wave(4, 4, 2), b), ("=",))

    def test_observed_zero_and_unavailable_counts(self):
        zero = Wave(10, 8, 0)
        self.assertEqual(zero.observed, 0)
        self.assertEqual(zero.bounds, (0, Fraction(1, 5)))
        for wave in (Wave(10, 0, None), Wave(10, 8, None), Wave(10, 10, None)):
            self.assertIsNone(wave.observed)
            self.assertEqual(wave.bounds, (0, 1))
        self.assertEqual(Wave(10, 8, None).missing, 2)

    def test_all_small_completions(self):
        # The first r people responded. Enumerate every full yes/no vector
        # consistent with the report, including unavailable yes counts.
        completions = {}
        for n in range(1, 6):
            for r in range(n + 1):
                for yes in [None] + (list(range(r + 1)) if r else []):
                    wave = Wave(n, r, yes)
                    shares = {Fraction(sum(bits), n) for bits in product((0, 1), repeat=n)
                              if yes is None or sum(bits[:r]) == yes}
                    self.assertEqual(wave.bounds, (min(shares), max(shares)))
                    completions[wave] = shares
        for a, b in product(completions, repeat=2):
            expected = {"<" if x < y else ">" if x > y else "="
                        for x in completions[a] for y in completions[b]}
            self.assertEqual(possible_orders(a, b), tuple(sorted(expected)), (a, b))

    def test_reject_impossible_counts(self):
        for counts in ((0, 0, None), (1_000_001, 1, 1), (1, -1, None), (2, 3, 0),
                       (1, 0, 0), (4, 2, -1), (4, 2, 3), (True, 1, 1),
                       (1, True, 1), (1, 1, False), (1, 1.0, None), (1, 1, "0")):
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                Wave(*counts)
        self.assertEqual(Wave(1_000_000, 1, 1).bounds, (Fraction(1, 1_000_000), 1))

    def test_count_fixture(self):
        reader = fixture("attribute-count")
        for count in (-1, 0, 1, 99, 100, 101):
            result = reader.run("attribute-count", id="premise", subject="task-1",
                                cohort="night", count=count, reported=True)
            self.assertEqual(result["status"], "unqualified")
            if result["value"]:
                self.assertEqual(Wave(100, 100, count).observed, Fraction(count, 100))
            else:
                with self.assertRaises(ValueError):
                    Wave(100, 100, count)
        for record, expected in (("premise", False), ("conflict", None)):
            result = reader.run("attribute-count", id=record, subject="task-1",
                                cohort="night", count=0, reported=record == "conflict")
            self.assertIs(result["value"], expected)

    def test_window_fixture(self):
        reader = fixture("comparable-series")
        for start, days in product((-1, 0, 1, 7, 13, 14, 21), (6, 7, 8)):
            result = reader.run("comparable-series", id="premise", metric="elapsed-ms",
                                population="operators", method="clock", start=start, duration=days)
            self.assertEqual(result["status"], "unqualified")
            self.assertIs(result["value"], not obstacles(start, days, []))
        self.assertEqual(obstacles(6, 8, ["method"]), ["method", "duration", "overlap"])

    def test_command(self):
        output = run("3 2 1 2 2 1")
        self.assertIn("Among answers | A vs B | =", output)
        self.assertIn("Possible with all answers | A vs B | < >", output)
        output = run("10 0 na 10 8 na")
        self.assertIn("no answers", output)
        self.assertIn("yes count unavailable", output)
        self.assertIn("Among answers | A vs B | unknown", output)
        for option in CHANGES:
            output = run("10 5 4 10 10 7 --changed " + option)
            self.assertIn("Order withheld | " + option, output)
            self.assertNotIn("A vs B", output)
        self.assertIn("Order withheld | overlap", run("10 5 4 10 10 7 --start 13"))

    def test_invalid_command(self):
        for text in ("10 4 5", "10 4 5 10 0 na", "10 0 0 10 1 0", "10 1 na 1 1 na --days 0",
                     "10 na 0 10 1 0", "10 1 0 10 1 0 --changed bad", "10 1 0 10 1 0 --start 1000001"):
            with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as error:
                run(text)
            self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
