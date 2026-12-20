import time
import multiprocessing
from concurrent.futures import ProcessPoolExecutor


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


def main():
    numbers = [1, 2, 3, 4]

    expected = [calculate(number) for number in numbers]

    times = []
    results = []

    for run in range(RUNS):
        start_time = time.perf_counter()

        with ProcessPoolExecutor(
            max_workers=4,
            mp_context=multiprocessing.get_context()
        ) as executor:
            results = list(executor.map(calculate, numbers))

        end_time = time.perf_counter()
        times.append(end_time - start_time)

        print(f"Запуск {run + 1}: {times[-1]:.4f} секунд")

    average_time = sum(times) / RUNS

    print("\nРезультаты:")
    print(results)

    print("\nПроверка результатов:", results == expected)
    print(f"Среднее время: {average_time:.4f} секунд")


if __name__ == "__main__":
    main()