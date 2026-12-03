import threading
import time

slots = threading.Semaphore(2)

def download(name):
    with slots:
        print(f"{name} entered")
        time.sleep(1)
        print(f"{name} left")

threads = [threading.Thread(target=download, args=(i,))
           for i in range(1, 6)]
for t in threads:
    t.start()
for t in threads:
    t.join()
