import threading


def safe_shared_counter(thread_count=5, increments_per_thread=1000):
    counter = {"value": 0}
    lock = threading.Lock()

    def worker():
        for _ in range(increments_per_thread):
            with lock:
                counter["value"] += 1

    threads = [threading.Thread(target=worker) for _ in range(thread_count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    print(f"Final counter: {counter['value']}")
    return counter["value"]

