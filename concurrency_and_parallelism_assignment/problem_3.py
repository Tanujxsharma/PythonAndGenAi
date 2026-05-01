from multiprocessing import Pool


def _factorial(number):
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


def parallel_factorials(numbers):
    with Pool() as pool:
        results = pool.map(_factorial, numbers)
    print(" ".join(str(result) for result in results))
    return results

