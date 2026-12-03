import queue
import threading

jobs = queue.PriorityQueue()
jobs.put((3, 0, "Backup"))
jobs.put((1, 1, "Urgent order"))
jobs.put((2, 2, "Normal order"))
jobs.put((1, 3, "Urgent message"))
jobs.put((99, 4, None))

def worker():
    while True:
        priority, seq, task = jobs.get()
        try:
            if task is None:
                return
            print(f"Priority {priority}: {task}")
        finally:
            jobs.task_done()

t = threading.Thread(target=worker)
t.start()
jobs.join()
t.join()
