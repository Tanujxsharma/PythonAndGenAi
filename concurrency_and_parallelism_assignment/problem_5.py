from multiprocessing import Pool


def _process_file(file_name):
    return f"Processed {file_name}"


def process_files(file_names):
    with Pool() as pool:
        results = pool.map(_process_file, file_names)
    for result in results:
        print(result)
    return results

