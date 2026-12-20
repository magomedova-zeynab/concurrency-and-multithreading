#решение с искусственной задержкой
import threading
import time

counter = 0


def increment():
    global counter

    for i in range(100000):
        value = counter
        time.sleep(0.000001)
        counter = value + 1


threads = []

for i in range(5):
    thread = threading.Thread(target=increment)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Итоговое значение счётчика:", counter)
print("Ожидаемое значение: 500000")