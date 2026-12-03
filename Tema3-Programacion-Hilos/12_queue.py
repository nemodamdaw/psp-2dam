import queue
import threading
import time

jobs = queue.Queue()

def worker():
    while True:
        job = jobs.get()
        try:
            if job is None:
                return
            time.sleep(0.5)
            print(f"{threading.current_thread().name}: {job}")
        finally:
            jobs.task_done()

threads = [threading.Thread(target=worker, name=f"Worker-{i}")
           for i in range(2)]
for t in threads:
    t.start()
for job in ["A", "B", "C", "D"]:
    jobs.put(job)
jobs.join()

for _ in threads:
    jobs.put(None)
jobs.join()
for t in threads:
    t.join()
print("All jobs finished")
