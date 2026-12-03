import logging
from concurrent.futures import ThreadPoolExecutor

logging.basicConfig(
    level=logging.INFO,
    format="%(threadName)s | %(message)s")

def divide(number):
    logging.info("Dividing by %s", number)
    return 100 / number

with ThreadPoolExecutor(max_workers=2) as executor:
    futures = [executor.submit(divide, n) for n in [2, 0, 5]]
    results = []
    for f in futures:
        try:
            results.append(f.result())
        except ZeroDivisionError:
            logging.exception("Invalid divisor")

assert results == [50.0, 20.0]
print("Tests passed")
