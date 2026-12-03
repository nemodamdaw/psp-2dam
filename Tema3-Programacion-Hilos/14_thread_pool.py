from concurrent.futures import ThreadPoolExecutor
import time

def calculate(order):
    name, quantity, price = order
    time.sleep(0.5)
    return name, quantity * price

orders = [("A", 2, 10), ("B", 3, 5), ("C", 1, 8)]

with ThreadPoolExecutor(max_workers=2) as executor:
    futures = [executor.submit(calculate, o) for o in orders]
    for f in futures:
        name, total = f.result()
        print(name, total)
print("Done")
