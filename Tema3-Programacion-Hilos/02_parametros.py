import os
import threading
import time

def task(name, seconds):
    thread = threading.current_thread()
    print(f"{thread.name}: PID={os.getpid()}, task={name}")
    time.sleep(seconds)

threads = [
    threading.Thread(target=task, args=("Files", 1), name="Worker-1"),
    threading.Thread(target=task, args=("Network", 2), name="Worker-2")
]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Main finished")
