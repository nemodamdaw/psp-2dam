import threading
import time

def work():
    time.sleep(2)

t = threading.Thread(target=work, name="Worker")
print("Before:", t.is_alive())
t.start()
print("Started:", t.is_alive())
t.join(timeout=0.5)
print("After 0.5 s:", t.is_alive())
t.join()
print("Finished:", t.is_alive())
