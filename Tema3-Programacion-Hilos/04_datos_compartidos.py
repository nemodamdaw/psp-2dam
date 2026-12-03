import threading

def calculate(numbers, results, index):
    results[index] = sum(numbers)

results = [0, 0]
t1 = threading.Thread(
    target=calculate, args=([1, 2, 3], results, 0))
t2 = threading.Thread(
    target=calculate, args=([4, 5, 6], results, 1))
t1.start()
t2.start()
t1.join()
t2.join()
print(results)
print("Total:", sum(results))
