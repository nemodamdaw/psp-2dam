import threading
import time

def download(name):
    print(f"Starting {name}")
    time.sleep(2)
    print(f"Finished {name}")

start = time.perf_counter()
t1 = threading.Thread(target=download, args=("A",))
t2 = threading.Thread(target=download, args=("B",))
t1.start()
t2.start()
t1.join()
t2.join()
print(f"Time: {time.perf_counter() - start:.2f} s")
