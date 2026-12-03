import threading

lock = threading.RLock()

def inner():
    with lock:
        print("Inner protected")

def outer():
    with lock:
        print("Outer protected")
        inner()

t = threading.Thread(target=outer)
t.start()
t.join()
print("Finished")
