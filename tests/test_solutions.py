"""Local tests; passing them does not establish HackerRank acceptance."""
import importlib.util
from pathlib import Path
import random
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(folder, name):
    spec = importlib.util.spec_from_file_location(folder, ROOT / folder / "solution.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, name)


diagonal = load("diagonal_difference", "diagonalDifference")
dynamic = load("dynamic_array", "dynamicArray")
convert = load("time_conversion", "timeConversion")
compare = load("compare_the_triplets", "compareTriplets")
matching = load("sparse_arrays", "matchingStrings")


class SolutionTests(unittest.TestCase):
    def test_diagonal_sample_and_singleton(self):
        self.assertEqual(diagonal([[11, 2, 4], [4, 5, 6], [10, 8, -12]]), 15)
        self.assertEqual(diagonal([[-42]]), 0)

    def test_diagonal_random_reference(self):
        rng = random.Random(311)
        for n in range(1, 40):
            matrix = [[rng.randint(-100, 100) for _ in range(n)] for _ in range(n)]
            left = sum(matrix[i][j] for i in range(n) for j in range(n) if i == j)
            right = sum(matrix[i][j] for i in range(n) for j in range(n) if i + j == n - 1)
            self.assertEqual(diagonal(matrix), abs(left - right))

    def test_dynamic_sample(self):
        self.assertEqual(dynamic(2, [[1, 0, 5], [1, 1, 7], [1, 0, 3], [2, 1, 0], [2, 1, 1]]), [7, 3])

    def test_dynamic_last_answer_routing(self):
        self.assertEqual(dynamic(1, [[1, 0, 8], [1, 0, 9], [2, 0, 3], [2, 9, 100]]), [9, 8])
        self.assertEqual(dynamic(3, [[1, 0, 20], [1, 1, 30], [2, 1, 0], [2, 30, 0]]), [30, 20])
        self.assertEqual(dynamic(2, [[1, 0, 5]]), [])

    def test_dynamic_large_append(self):
        queries = [[1, 0, i] for i in range(100000)] + [[2, 0, 99999]]
        self.assertEqual(dynamic(1, queries), [99999])

    def test_time_midnight_noon_and_sample(self):
        for source, target in [("12:00:00AM", "00:00:00"), ("12:00:00PM", "12:00:00"),
                               ("07:05:45PM", "19:05:45"), ("01:00:00AM", "01:00:00")]:
            self.assertEqual(convert(source), target)

    def test_time_all_hours_minutes(self):
        for hour in range(24):
            for minute in range(60):
                clock = f"{hour % 12 or 12:02d}:{minute:02d}:59{'AM' if hour < 12 else 'PM'}"
                self.assertEqual(convert(clock), f"{hour:02d}:{minute:02d}:59")

    def test_triplets_ties_and_wins(self):
        self.assertEqual(compare([5, 6, 7], [3, 6, 10]), [1, 1])
        self.assertEqual(compare([1, 1, 1], [1, 1, 1]), [0, 0])
        self.assertEqual(compare([100, 100, 100], [1, 1, 1]), [3, 0])
        self.assertEqual(compare([1, 1, 1], [100, 100, 100]), [0, 3])

    def test_sparse_sample_and_missing_queries(self):
        self.assertEqual(matching(["aba", "baba", "aba", "xzxb"], ["aba", "xzxb", "ab"]), [2, 1, 0])
        self.assertEqual(matching(["A", "a", "a"], ["a", "A", "missing", "a"]), [2, 1, 0, 2])

    def test_sparse_random_reference(self):
        rng = random.Random(8)
        for _ in range(50):
            strings = [rng.choice(["a", "aa", "ab", "b"]) for _ in range(100)]
            queries = [rng.choice(["a", "aa", "ab", "b", "missing"]) for _ in range(50)]
            self.assertEqual(matching(strings, queries), [strings.count(q) for q in queries])

    def test_standalone_input_output(self):
        examples = [
            ("diagonal_difference", "3\n11 2 4\n4 5 6\n10 8 -12\n", "15"),
            ("dynamic_array", "2 5\n1 0 5\n1 1 7\n1 0 3\n2 1 0\n2 1 1\n", "7\n3"),
            ("time_conversion", "07:05:45PM\n", "19:05:45"),
            ("compare_the_triplets", "5 6 7\n3 6 10\n", "1 1"),
            ("sparse_arrays", "4\naba\nbaba\naba\nxzxb\n3\naba\nxzxb\nab\n", "2\n1\n0"),
        ]
        for folder, data, expected in examples:
            with self.subTest(problem=folder):
                result = subprocess.run([sys.executable, str(ROOT / folder / "solution.py")],
                                        input=data, text=True, capture_output=True, check=True)
                self.assertEqual(result.stdout.strip(), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
