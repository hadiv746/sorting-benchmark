import time
import tracemalloc
from algorithms import ALGORITHMS
from core.data_generator import generate_batches
from core.report_data import ALGORITHMS_REPORT_DATA

def benchmark_by_size(size, batch_count=10):
    batches = generate_batches(size, batch_count)
    results = dict()

    for (name, sort_func) in ALGORITHMS.items():
        total_time_ms = 0
        total_memory_bytes = 0
        total_comparison = 0
        total_changes = 0

        for batch in batches:
            start = time.perf_counter()
            output = sort_func(batch)
            end = time.perf_counter()

            total_time_ms += (end - start) * 1000
            total_comparison += output["comparison_numbers"]
            total_changes += output["changed_numbers"]

            tracemalloc.start()
            sort_func(batch)
            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            total_memory_bytes += peak

        results[name] = {
            "avg_time_ms": round(total_time_ms / batch_count, 4),
            "avg_memory_bytes": round(total_memory_bytes / batch_count, 2),
            "avg_comparison": round(total_comparison / batch_count, 2),
            "avg_changes": round(total_changes / batch_count, 2),
            "theory": ALGORITHMS_REPORT_DATA[name]
        }

    return results

def run_all_benchmarks(sizes=(20, 100), batch_count=10):
    all_reports = dict()

    for size in sizes:
        all_reports[size] = benchmark_by_size(size, batch_count)

    return all_reports

if __name__ == "__main__":
    result = run_all_benchmarks()
    print(result)