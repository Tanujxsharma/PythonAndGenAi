import threading
import time


def threaded_timer(interval=2, repeats=2, message="System alive..."):
    def worker():
        for _ in range(repeats):
            time.sleep(interval)
            print(message)

    thread = threading.Thread(target=worker)
    thread.start()
    thread.join()

