import threading
import time

condition = threading.Condition()
items = []

def consumer():
    with condition:
        condition.wait_for(lambda: len(items) > 0)
        item = items.pop(0)
    print("Received:", item)

def producer():
    time.sleep(1)
    with condition:
        items.append("Order-1")
        condition.notify_all()

t1 = threading.Thread(target=consumer)
t2 = threading.Thread(target=producer)
t1.start()
t2.start()
t1.join()
t2.join()
