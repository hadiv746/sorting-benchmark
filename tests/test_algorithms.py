import unittest
from core import data_generator, benchmark
from algorithms import ALGORITHMS

class TestSorting(unittest.TestCase):
    def test_all_algorithms_correctness_and_copy(self):
        test_cases = [
            [],
            [7],
            [5, 4, 3, 2, 1],
            [1, 3, 5, 7, 9],
            [2, 0, 2, 5, 0, 5],
            data_generator.generate_random_list(20)
        ]

        for (name, sort_func) in ALGORITHMS.items():
            for case in test_cases:
                original_snapshot = case.copy()
                result = sort_func(case)

                
                self.assertEqual(sorted(case), result["sorted_data"])
                self.assertEqual(case, original_snapshot)

    def test_benchmark_output(self):
        report = benchmark.run_all_benchmarks(sizes=[20], batch_count=2)
        self.assertIn(20, report)
        self.assertEqual(len(report[20]), len(ALGORITHMS))

if __name__ == "__main__":
    unittest.main()