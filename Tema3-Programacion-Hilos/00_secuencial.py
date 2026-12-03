import time

def download(name):
    print(f"Starting {name}")
    time.sleep(2)
    print(f"Finished {name}")

start = time.perf_counter()
download("A")
download("B")
print(f"Time: {time.perf_counter() - start:.2f} s")
