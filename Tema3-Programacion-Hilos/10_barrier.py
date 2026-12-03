import threading
import time

barrier = threading.Barrier(3)

def prepare(name, seconds):
    time.sleep(seconds)
    print(f"{name} ready")
    try:
        barrier.wait(timeout=5)
        print(f"{name} starts phase 2")
    except threading.BrokenBarrierError:
        print(f"{name}: barrier broken")

threads = [threading.Thread(target=prepare, args=(n, s))
           for n, s in [("A", 0.5), ("B", 1), ("C", 2)]]
for t in threads:
    t.start()
for t in threads:
    t.join()
