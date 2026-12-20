import threading
import time

counter = 0
lock = threading.Lock()


def increment_without_lock():
    global counter

    for i in range(100000):
        value = counter
        time.sleep(0.000001)
        counter = value + 1


def increment_with_lock():
    global counter

    for i in range(100000):
        with lock:
            value = counter
            time.sleep(0.000001)
            counter = value + 1


def run_test(function):
    global counter
    counter = 0

    threads = []

    start_time = time.perf_counter()

    for i in range(5):
        thread = threading.Thread(target=function)
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.perf_counter()

    print("Результат:", counter)
    print("Время:", round(end_time - start_time, 3), "сек.")
    print()


print("Без блокировки:")
run_test(increment_without_lock)

print("С блокировкой:")
run_test(increment_with_lock)