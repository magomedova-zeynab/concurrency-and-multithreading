
import math
import time
import multiprocessing
from concurrent.futures import ProcessPoolExecutor


# Функция вычисления факториала
def calculate_factorial(number):
    if number < 0:
        raise ValueError("Число не может быть отрицательным")

    return math.factorial(number)


# Функция для отдельного процесса
def calculate_process(number, result_queue):
    try:
        result = calculate_factorial(number)
        result_queue.put((number, result, None))
    except Exception as error:
        result_queue.put((number, None, str(error)))


# 1. Последовательное выполнение
def sequential_execution(numbers):
    print("\nПоследовательное выполнение:")

    start_time = time.perf_counter()

    results = []

    for number in numbers:
        try:
            result = calculate_factorial(number)
            results.append((number, result))
            print(f"{number}! = {result}")
        except Exception as error:
            print(f"Ошибка при вычислении {number}!: {error}")

    end_time = time.perf_counter()

    print("Время выполнения:",
          round(end_time - start_time, 3), "сек.")

    return results, end_time - start_time


# 2. Выполнение с помощью multiprocessing.Process
def process_execution(numbers):
    print("\nВыполнение с multiprocessing.Process:")

    result_queue = multiprocessing.Queue()
    processes = []

    start_time = time.perf_counter()

    for number in numbers:
        process = multiprocessing.Process(
            target=calculate_process,
            args=(number, result_queue)
        )

        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    results = []

    for i in range(len(numbers)):
        try:
            results.append(result_queue.get(timeout=5))
        except Exception as error:
            print("Ошибка получения результата:", error)

    end_time = time.perf_counter()

    for number, result, error in sorted(results):
        if error is not None:
            print(f"Ошибка при вычислении {number}!: {error}")
        else:
            print(f"{number}! = {result}")

    print("Время выполнения:",
          round(end_time - start_time, 3), "сек.")

    result_queue.close()

    return results, end_time - start_time


# 3. Выполнение с ProcessPoolExecutor
def executor_execution(numbers):
    print("\nВыполнение с ProcessPoolExecutor:")

    start_time = time.perf_counter()

    results = []

    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = {}

        for number in numbers:
            future = executor.submit(calculate_factorial, number)
            futures[future] = number

        for future, number in futures.items():
            try:
                result = future.result()
                results.append((number, result))
                print(f"{number}! = {result}")
            except Exception as error:
                print(f"Ошибка при вычислении {number}!: {error}")

    end_time = time.perf_counter()

    print("Время выполнения:",
          round(end_time - start_time, 3), "сек.")

    return results, end_time - start_time


if __name__ == "__main__":

    numbers = list(range(100, 120))

    sequential_results, sequential_time = sequential_execution(numbers)

    process_results, process_time = process_execution(numbers)

    executor_results, executor_time = executor_execution(numbers)

    print("\nСравнение времени выполнения:")
    print(f"Последовательно: {sequential_time:.3f} сек.")
    print(f"Process:         {process_time:.3f} сек.")
    print(f"ProcessPool:     {executor_time:.3f} сек.")

    print("\nПроверка результатов:")

    print("Process совпадает с последовательным:",
          sorted((n, r) for n, r, e in process_results if e is None)
          == sorted(sequential_results))

    print("ProcessPool совпадает с последовательным:",
          sorted(executor_results) == sorted(sequential_results))