
import time
import threading


LIMIT = 150000
REPEATS = 4
RUNS = 3


def calculate(number):
    total = 0

    for j in range(REPEATS):
        for i in range(1, LIMIT + 1):
            value = i * number
            total += value ** 2 + value ** 3

    return total


def worker(number, results, lock):
    result = calculate(number)

    with lock:
        results.append((number, result))


def main():
    numbers = [1, 2, 3, 4]

    expected = [calculate(number) for number in numbers]

    times = []
    results = []

    for run in range(RUNS):
        results = []
        threads = []
        lock = threading.Lock()

        start_time = time.perf_counter()

        for number in numbers:
            thread = threading.Thread(
                target=worker,
                args=(number, results, lock)
            )
            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        end_time = time.perf_counter()
        times.append(end_time - start_time)

        results.sort(key=lambda x: x[0])
        results = [result for number, result in results]

        print(f"Запуск {run + 1}: {times[-1]:.4f} секунд")

    average_time = sum(times) / RUNS

    print("\nРезультаты:")
    print(results)

    print("\nПроверка результатов:", results == expected)
    print(f"Среднее время: {average_time:.4f} секунд")


if __name__ == "__main__":
    main()