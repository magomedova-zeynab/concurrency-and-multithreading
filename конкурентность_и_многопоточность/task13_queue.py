import multiprocessing
import random
import time


def calculate_numbers(input_queue, output_queue):
    numbers = input_queue.get()

    result = {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers)
    }

    output_queue.put(result)


if __name__ == "__main__":
    input_queue = multiprocessing.Queue()
    output_queue = multiprocessing.Queue()

    numbers = [random.randint(1, 100) for i in range(100)]

    print("Список чисел:")
    print(numbers)

    start_time = time.perf_counter()

    process = multiprocessing.Process(
        target=calculate_numbers,
        args=(input_queue, output_queue)
    )

    process.start()

    input_queue.put(numbers)

    result = output_queue.get()

    process.join()

    input_queue.close()
    output_queue.close()

    end_time = time.perf_counter()

    print("\nРезультаты вычислений:")
    print("Сумма:", result["sum"])
    print("Среднее:", result["average"])
    print("Минимум:", result["min"])
    print("Максимум:", result["max"])

    print(f"\nВремя выполнения: {end_time - start_time:.6f} секунд")