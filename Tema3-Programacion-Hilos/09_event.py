import threading
import time

stop = threading.Event()

def monitor():
    while not stop.wait(0.5):
        print("Checking service")
    print("Monitor stopped")

t = threading.Thread(target=monitor)
t.start()
time.sleep(2.2)
stop.set()
t.join()
print("Main finished")
