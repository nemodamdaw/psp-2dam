import threading

counter = 0
barrier = threading.Barrier(2)

def increment():
    global counter
    old_value = counter
    barrier.wait()
    counter = old_value + 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
t1.start()
t2.start()
t1.join()
t2.join()
print("Counter:", counter)
