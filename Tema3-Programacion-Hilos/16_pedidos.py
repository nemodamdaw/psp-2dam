import queue
import threading
import time

orders = [(101, 2, 10), (102, 3, 5), (103, 1, 8),
          (104, 4, 7), (105, 2, 12)]
jobs = queue.Queue()
slots = threading.Semaphore(2)
lock = threading.Lock()
results = {}

def worker():
    while True:
        order = jobs.get()
        try:
            if order is None:
                return
            order_id, quantity, price = order
            with slots:
                time.sleep(0.3)
                total = quantity * price
            with lock:
                results[order_id] = total
            print(f"{threading.current_thread().name}: {order_id}")
        finally:
            jobs.task_done()

threads = [threading.Thread(target=worker, name=f"Worker-{i}")
           for i in range(3)]
for t in threads:
    t.start()
for order in orders:
    jobs.put(order)
jobs.join()

for _ in threads:
    jobs.put(None)
jobs.join()
for t in threads:
    t.join()

for order_id in sorted(results):
    print(order_id, results[order_id])
print("Total:", sum(results.values()))
assert len(results) == len(orders)
assert sum(results.values()) == 95
