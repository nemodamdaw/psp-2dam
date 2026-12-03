import threading
import time

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for _ in range(100):
        with lock:
            old_value = counter
            time.sleep(0.001)
            counter = old_value + 1

threads = [threading.Thread(target=increment)
           for _ in range(3)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Counter:", counter)
assert counter == 300
