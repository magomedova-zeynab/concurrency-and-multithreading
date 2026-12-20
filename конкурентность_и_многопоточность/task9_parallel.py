import multiprocessing
import time


def calculate(number):
    result = 0

    for i in range(1, number + 1):
        result += i * i

    return result


def calculate_process(number, result_queue):
    result = calculate(number)
    result_queue.put((number, result))


if __name__ == "__main__":
    numbers = [500000, 600000, 700000, 800000]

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
        results.append(result_queue.get())

    end_time = time.perf_counter()

    for number, result in sorted(results):
        print(f"Сумма квадратов от 1 до {number}: {result}")

    print("\nОбщее время выполнения:",
          round(end_time - start_time, 3), "сек.")

    result_queue.close()
