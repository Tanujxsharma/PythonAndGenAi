from time import perf_counter


def measure_time(func):
    """Run func, print elapsed time, and return func's result."""
    start = perf_counter()
    result = func()
    elapsed_ms = (perf_counter() - start) * 1000
    print(f"Execution time: {elapsed_ms:.3f} ms")
    return result

